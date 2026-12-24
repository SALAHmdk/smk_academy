-- Freemium renforcé : modules de découverte configurables, quota quotidien d'offres d'emploi
-- appliqué dans la base, réglages et statistiques pour l'administration.

-- 1. Modules de découverte : nombre de modules offerts par formation Premium (1 par défaut).
alter table public.courses add column if not exists free_modules smallint not null default 1
  check (free_modules between 0 and 20);

create or replace function private.module_is_public(p_module_id uuid)
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1
    from public.modules m
    join public.courses c on c.id = m.course_id
    where m.id = p_module_id and m.status = 'published' and c.status = 'published'
      and (not c.is_premium or m.position <= c.free_modules or private.has_premium((select auth.uid())))
  );
$$;

-- Le statut Gratuit / Premium se décide désormais dans l'administration : l'import de contenu ne
-- l'écrase plus lors d'une mise à jour (il reste utilisé à la création d'une formation).
do $$
declare d text;
begin
  d := pg_get_functiondef('public.content_import_course(text, jsonb)'::regprocedure);
  if position('is_premium = excluded.is_premium, ' in d) = 0 then
    raise exception 'content_import_course : clause is_premium introuvable';
  end if;
  execute replace(d, 'is_premium = excluded.is_premium, ', '');
end $$;

-- 2. Réglages lisibles par tous (aucun secret), modifiables uniquement par les admins via RPC.
create table public.app_settings (
  key text primary key,
  value jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.app_settings enable row level security;
revoke all on public.app_settings from anon, authenticated;
grant select on public.app_settings to anon, authenticated;
create policy "app_settings: lecture publique" on public.app_settings for select to anon, authenticated using (true);
insert into public.app_settings (key, value) values ('jobs_free_daily_limit', '10') on conflict do nothing;

-- Sources d'offres : « metered » = soumise au quota gratuit. À n'activer que si les conditions
-- de la source l'autorisent (Arbeitnow : usage commercial sur accord ; France Travail : accès gratuit).
create table public.job_sources (
  source text primary key,
  label text not null,
  metered boolean not null default false,
  note text not null default ''
);
alter table public.job_sources enable row level security;
revoke all on public.job_sources from anon, authenticated;
grant select on public.job_sources to anon, authenticated;
create policy "job_sources: lecture publique" on public.job_sources for select to anon, authenticated using (true);
insert into public.job_sources (source, label, metered, note) values
  ('arbeitnow', 'Arbeitnow', false, 'API gratuite ; usage commercial soumis à un accord avec Arbeitnow (contact sur arbeitnow.com).'),
  ('france_travail', 'France Travail', false, 'Vérifier les conditions de l''API Offres d''emploi avant toute restriction d''accès.'),
  ('adzuna', 'Adzuna', false, 'Vérifier les conditions de l''API Adzuna avant toute restriction d''accès.')
on conflict do nothing;

-- 3. Détails des offres : plus de lecture directe de l'URL, du salaire ni des compétences.
-- Seules les colonnes d'aperçu restent lisibles ; le reste passe par jobs_search / job_open.
revoke select on public.jobs from anon, authenticated;
grant select (id, source, title, company, location, contract, remote, published_at) on public.jobs to anon, authenticated;

-- Consultations : une ligne par compte, offre et jour (heure de Paris).
create table private.job_views (
  user_id uuid not null references auth.users (id) on delete cascade,
  job_id uuid not null references public.jobs (id) on delete cascade,
  day date not null default (now() at time zone 'Europe/Paris')::date,
  created_at timestamptz not null default now(),
  primary key (user_id, day, job_id)
);
create index job_views_day_idx on private.job_views (day);
create index job_views_job_idx on private.job_views (job_id);

create or replace function private.jobs_limit()
returns integer language sql stable set search_path = '' as $$
  select coalesce((select (value #>> '{}')::int from public.app_settings where key = 'jobs_free_daily_limit'), 10);
$$;

create or replace function private.job_unlocked(p_user uuid, p_job uuid, p_source text)
returns boolean language sql stable security definer set search_path = '' as $$
  select not coalesce((select metered from public.job_sources where source = p_source), false)
    or private.has_premium(p_user)
    or exists (select 1 from private.job_views v where v.user_id = p_user and v.job_id = p_job
               and v.day = (now() at time zone 'Europe/Paris')::date);
$$;

create or replace function public.jobs_quota()
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare v_uid uuid := auth.uid();
begin
  return jsonb_build_object(
    'limit', private.jobs_limit(),
    'metered', exists (select 1 from public.job_sources where metered),
    'premium', v_uid is not null and private.has_premium(v_uid),
    'used', case when v_uid is null then 0 else (select count(*) from private.job_views
      where user_id = v_uid and day = (now() at time zone 'Europe/Paris')::date) end);
end;
$$;

-- Recherche : URL, salaire et compétences ne sont renvoyés que pour les offres débloquées.
create or replace function public.jobs_search(p_q text default '', p_contract text default '', p_remote boolean default false)
returns table (id uuid, source text, title text, company text, location text, contract text, remote boolean,
               published_at timestamptz, salary text, tags text[], url text, unlocked boolean)
language sql stable security definer set search_path = '' as $$
  select j.id, j.source, j.title, j.company, j.location, j.contract, j.remote, j.published_at,
         case when u.ok then j.salary end, case when u.ok then j.tags else '{}'::text[] end,
         case when u.ok then j.url end, u.ok
  from public.jobs j
  cross join lateral (select (select auth.uid()) is not null
                        and private.job_unlocked((select auth.uid()), j.id, j.source) as ok0,
                      not coalesce((select s.metered from public.job_sources s where s.source = j.source), false) as free) f
  cross join lateral (select f.ok0 or f.free as ok) u
  where (coalesce(p_q, '') = '' or strpos(lower(j.title || ' ' || j.company || ' ' || j.location), lower(left(p_q, 80))) > 0)
    and (coalesce(p_contract, '') = '' or j.contract = p_contract)
    and (not coalesce(p_remote, false) or j.remote)
  order by j.published_at desc
  limit 60;
$$;

-- Ouverture d'une offre : consomme une consultation gratuite (une seule par offre et par jour).
create or replace function public.job_open(p_job_id uuid)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  v_uid uuid := auth.uid();
  v_job public.jobs;
  v_today date := (now() at time zone 'Europe/Paris')::date;
  v_used int;
  v_limit int := private.jobs_limit();
begin
  select * into v_job from public.jobs where id = p_job_id;
  if not found then return jsonb_build_object('status', 'not_found'); end if;
  if v_uid is null then
    return jsonb_build_object('status', 'login', 'title', v_job.title, 'company', v_job.company);
  end if;
  perform pg_advisory_xact_lock(hashtext('job_views:' || v_uid::text));  -- pas de dépassement en parallèle
  if not private.job_unlocked(v_uid, v_job.id, v_job.source) then
    select count(*) into v_used from private.job_views where user_id = v_uid and day = v_today;
    if v_used >= v_limit then
      return jsonb_build_object('status', 'limit', 'used', v_used, 'limit', v_limit,
        'title', v_job.title, 'company', v_job.company);
    end if;
  end if;
  insert into private.job_views (user_id, job_id, day) values (v_uid, v_job.id, v_today) on conflict do nothing;
  return jsonb_build_object('status', 'ok', 'job', to_jsonb(v_job) - 'dedupe_key' - 'external_id');
end;
$$;

-- 4. Administration
create or replace function public.admin_set_jobs_settings(p_limit integer, p_metered text[])
returns void language plpgsql security definer set search_path = '' as $$
begin
  perform private.require_admin();
  if p_limit is null or p_limit < 0 or p_limit > 1000 then
    raise exception 'Quota invalide (0 à 1000)' using errcode = '22023';
  end if;
  insert into public.app_settings (key, value, updated_at) values ('jobs_free_daily_limit', to_jsonb(p_limit), now())
  on conflict (key) do update set value = excluded.value, updated_at = now();
  update public.job_sources set metered = source = any(coalesce(p_metered, '{}'));
  perform private.log_admin('UPDATE', 'app_settings', null,
    jsonb_build_object('jobs_free_daily_limit', p_limit, 'metered', p_metered));
end;
$$;

create or replace function public.admin_conversion_stats()
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare v_today date := (now() at time zone 'Europe/Paris')::date;
begin
  perform private.require_admin();
  return jsonb_build_object(
    'users', (select count(*) from auth.users),
    'premium_users', (select count(*) from auth.users u where private.premium_until(u.id) is not null),
    'subs_active', (select count(*) from public.subscriptions where status in ('active', 'trialing') and current_period_end > now()),
    'subs_ending', (select count(*) from public.subscriptions where status in ('active', 'trialing') and cancel_at_period_end and current_period_end > now()),
    'subs_past_due', (select count(*) from public.subscriptions where status = 'past_due'),
    'job_views_today', (select count(*) from private.job_views where day = v_today),
    'job_views_7d', (select count(*) from private.job_views where day > v_today - 7),
    'job_viewers_today', (select count(distinct user_id) from private.job_views where day = v_today),
    'job_limit_reached_today', (select count(*) from (select user_id from private.job_views where day = v_today
      group by user_id having count(*) >= private.jobs_limit()) x),
    'top_courses', coalesce((select jsonb_agg(t) from (select c.title, count(e.*) as enrollments
      from public.courses c join public.enrollments e on e.course_id = c.id
      group by c.title order by 2 desc limit 5) t), '[]'::jsonb),
    'top_jobs', coalesce((select jsonb_agg(t) from (select j.title, j.company, count(*) as views
      from private.job_views v join public.jobs j on j.id = v.job_id where v.day > v_today - 7
      group by j.title, j.company order by 3 desc limit 5) t), '[]'::jsonb)
  );
end;
$$;

revoke execute on function private.jobs_limit() from public, anon, authenticated;
revoke execute on function private.job_unlocked(uuid, uuid, text) from public, anon, authenticated;
revoke execute on function public.jobs_quota() from public;
revoke execute on function public.jobs_search(text, text, boolean) from public;
revoke execute on function public.job_open(uuid) from public;
revoke execute on function public.admin_set_jobs_settings(integer, text[]) from public, anon;
revoke execute on function public.admin_conversion_stats() from public, anon;
grant execute on function public.jobs_quota() to anon, authenticated;
grant execute on function public.jobs_search(text, text, boolean) to anon, authenticated;
grant execute on function public.job_open(uuid) to anon, authenticated;
grant execute on function public.admin_set_jobs_settings(integer, text[]) to authenticated;
grant execute on function public.admin_conversion_stats() to authenticated;

-- 5. Catalogue et offres : LLM rejoint les formations gratuites (outils d'IA), avantages à jour.
update public.courses set is_premium = false where slug = 'llm';
update public.plans set features = array[
  'Python, SQL, Excel et LLM (IA) en entier',
  'Un module de découverte de chacune des autres formations',
  'Exercices corrigés et quiz notés sur 20',
  'Offres d''emploi juniors et liens pour postuler',
  'Progression et tableau de bord'] where id = 'free';
update public.plans set features = array[
  'Tous les avantages Free',
  'Les 55 formations en entier : 825 leçons, 275 quiz',
  'Programmation, data, IA, cloud, cybersécurité, mobile et langues',
  'Mini-projets de fin de formation',
  'Consultation illimitée des offres d''emploi',
  'Résiliable à tout moment'] where id = 'premium_monthly';
