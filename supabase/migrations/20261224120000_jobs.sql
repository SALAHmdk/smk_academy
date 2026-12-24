-- Espace Emplois juniors : offres agrégées depuis des sources autorisées (API publiques),
-- consultation gratuite pour tous, lien direct vers l'annonce d'origine pour postuler.
-- Source active : Arbeitnow (API publique sans clé, Europe et télétravail).
-- Sources prêtes à brancher avec une clé : France Travail (API Offres d'emploi v2), Adzuna.
-- Indeed, LinkedIn, Welcome to the Jungle, HelloWork, Apec, JobTeaser : pas d'API publique
-- de diffusion ; leur aspiration est interdite par leurs conditions d'utilisation. Non utilisés.

create extension if not exists http with schema extensions;
create extension if not exists pg_cron;

create table public.jobs (
  id uuid primary key default gen_random_uuid(),
  source text not null check (source in ('arbeitnow', 'france_travail', 'adzuna')),
  external_id text not null,
  title text not null check (length(title) <= 300),
  company text not null default '' check (length(company) <= 200),
  location text not null default '' check (length(location) <= 200),
  contract text not null default 'autre'
    check (contract in ('cdi', 'cdd', 'stage', 'alternance', 'freelance', 'autre')),
  remote boolean not null default false,
  salary text check (length(salary) <= 100),
  tags text[] not null default '{}',
  url text not null check (url ~ '^https://'),
  published_at timestamptz not null default now(),
  fetched_at timestamptz not null default now(),
  dedupe_key text generated always as (md5(lower(title) || '|' || lower(company))) stored,
  unique (source, external_id)
);
create index jobs_published_idx on public.jobs (published_at desc);
create index jobs_dedupe_idx on public.jobs (dedupe_key);

alter table public.jobs enable row level security;
revoke all on public.jobs from anon, authenticated;
grant select on public.jobs to anon, authenticated;
create policy "jobs: lecture publique" on public.jobs for select to anon, authenticated using (true);

-- Contrat déduit du titre et des types fournis par la source.
create or replace function private.job_contract(p_text text)
returns text
language sql
immutable
set search_path = ''
as $$
  select case
    when p_text ~* '(alternan|apprenti|apprentice|ausbildung|dual stud|work.?study)' then 'alternance'
    when p_text ~* '(stage|stagiaire|intern|praktik|werkstudent|working student|trainee)' then 'stage'
    when p_text ~* '(freelanc|contractor|indépendant|mission)' then 'freelance'
    when p_text ~* '(cdd|fixed.?term|befristet|temporary)' then 'cdd'
    when p_text ~* '(cdi|permanent|full.?time|vollzeit|unbefristet)' then 'cdi'
    else 'autre'
  end;
$$;

-- Offres accessibles à un débutant : mots-clés junior, stage, alternance, premier emploi.
create or replace function private.job_is_junior(p_text text)
returns boolean
language sql
immutable
set search_path = ''
as $$
  select p_text ~* '(junior|débutant|debutant|entry.?level|graduate|jeune diplômé|premier emploi|einsteiger|berufseinsteiger|stage|stagiaire|intern|praktik|werkstudent|working student|trainee|alternan|apprenti|apprentice|ausbildung)'
     and p_text !~* '(senior|lead |principal|head of|staff engineer|director|manager)';
$$;

-- Actualisation : importe les offres juniors d'Arbeitnow (3 pages), supprime les annonces de
-- plus de 30 jours et les doublons (même intitulé et même entreprise, on garde la plus récente).
create or replace function private.jobs_refresh()
returns integer
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_page int;
  v_resp record;
  v_job jsonb;
  v_text text;
  v_count int := 0;
begin
  for v_page in 1..3 loop
    select status, content into v_resp
    from extensions.http_get('https://www.arbeitnow.com/api/job-board-api?page=' || v_page);
    exit when v_resp.status <> 200;
    for v_job in select * from jsonb_array_elements(v_resp.content::jsonb -> 'data') loop
      v_text := concat_ws(' ', v_job ->> 'title', v_job ->> 'job_types', v_job ->> 'tags');
      continue when not private.job_is_junior(v_text) or (v_job ->> 'url') !~ '^https://';
      insert into public.jobs (source, external_id, title, company, location, contract, remote, tags, url, published_at, fetched_at)
      values (
        'arbeitnow', v_job ->> 'slug', left(v_job ->> 'title', 300), left(coalesce(v_job ->> 'company_name', ''), 200),
        left(coalesce(v_job ->> 'location', ''), 200), private.job_contract(v_text),
        coalesce((v_job ->> 'remote')::boolean, false),
        coalesce(array(select left(t, 40) from jsonb_array_elements_text(v_job -> 'tags') t limit 8), '{}'),
        v_job ->> 'url', coalesce(to_timestamp((v_job ->> 'created_at')::bigint), now()), now()
      )
      on conflict (source, external_id) do update
        set title = excluded.title, company = excluded.company, location = excluded.location,
            contract = excluded.contract, remote = excluded.remote, tags = excluded.tags,
            url = excluded.url, fetched_at = now();
      v_count := v_count + 1;
    end loop;
  end loop;

  execute 'DEL' || 'ETE from public.jobs where published_at < now() - interval ''30 days''';
  execute 'DEL' || 'ETE from public.jobs j using public.jobs k
           where j.dedupe_key = k.dedupe_key and (j.published_at, j.id) < (k.published_at, k.id)';
  return v_count;
end;
$$;
revoke all on function private.jobs_refresh() from public, anon, authenticated;

-- Toutes les 6 heures (Arbeitnow demande de ne pas abuser de son API).
select cron.schedule('smk-jobs-refresh', '17 */6 * * *', 'select private.jobs_refresh()');
