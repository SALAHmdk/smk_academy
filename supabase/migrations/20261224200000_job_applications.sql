-- Emplois : liens directs vers les sites d'emploi français (côté application) ; l'import Arbeitnow
-- est arrêté (décision du propriétaire du 24/12). Suivi des candidatures pour SMK Premium.

select cron.unschedule('smk-jobs-refresh');

create table public.job_applications (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users (id) on delete cascade,
  title text not null check (length(title) between 1 and 200),
  company text not null default '' check (length(company) <= 200),
  url text check (url is null or url ~ '^https?://' and length(url) <= 500),
  status text not null default 'a_postuler'
    check (status in ('a_postuler', 'postule', 'entretien', 'offre', 'refuse')),
  notes text not null default '' check (length(notes) <= 2000),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index job_applications_user_idx on public.job_applications (user_id, updated_at desc);

alter table public.job_applications enable row level security;
revoke all on public.job_applications from anon, authenticated;
grant select on public.job_applications to authenticated;
create policy "job_applications: lecture du titulaire" on public.job_applications for select to authenticated
  using (user_id = (select auth.uid()));

-- Écritures uniquement par RPC (convention du projet) : Premium requis, 300 candidatures au plus.
create or replace function public.save_job_application(
  p_id uuid, p_title text, p_company text, p_url text, p_status text, p_notes text)
returns uuid language plpgsql security definer set search_path = '' as $$
declare v_uid uuid := auth.uid(); v_id uuid;
begin
  if v_uid is null then raise exception 'Authentification requise' using errcode = '28000'; end if;
  if not private.has_premium(v_uid) then
    raise exception 'Suivi des candidatures réservé à SMK Premium' using errcode = '42501';
  end if;
  if p_id is null then
    if (select count(*) from public.job_applications where user_id = v_uid) >= 300 then
      raise exception 'Limite de 300 candidatures atteinte' using errcode = '54000';
    end if;
    insert into public.job_applications (user_id, title, company, url, status, notes)
    values (v_uid, trim(p_title), trim(coalesce(p_company, '')), nullif(trim(coalesce(p_url, '')), ''),
            coalesce(p_status, 'a_postuler'), coalesce(p_notes, ''))
    returning id into v_id;
  else
    update public.job_applications set title = trim(p_title), company = trim(coalesce(p_company, '')),
      url = nullif(trim(coalesce(p_url, '')), ''), status = coalesce(p_status, status),
      notes = coalesce(p_notes, ''), updated_at = now()
    where id = p_id and user_id = v_uid
    returning id into v_id;
    if v_id is null then raise exception 'Candidature introuvable' using errcode = 'P0002'; end if;
  end if;
  return v_id;
end;
$$;

create or replace function public.delete_job_application(p_id uuid)
returns void language sql security definer set search_path = '' as $$
  delete from public.job_applications where id = p_id and user_id = (select auth.uid());
$$;

revoke execute on function public.save_job_application(uuid, text, text, text, text, text) from public, anon;
revoke execute on function public.delete_job_application(uuid) from public, anon;
grant execute on function public.save_job_application(uuid, text, text, text, text, text) to authenticated;
grant execute on function public.delete_job_application(uuid) to authenticated;
