-- Modèle freemium : dans une formation Premium, le module 1 reste ouvert à tous les inscrits
-- (leçons, exercices, quiz) ; les modules suivants demandent SMK Premium.
-- Les formations gratuites (Python, SQL, Excel) restent entièrement ouvertes.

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
      and (not c.is_premium or m.position = 1 or private.has_premium((select auth.uid())))
  );
$$;

-- L'inscription est ouverte à tous : le premier module est gratuit, la suite reste protégée
-- par module_is_public (lecture des leçons, touch_lesson, complete_lesson, submit_quiz).
create or replace function public.enroll_in_course(p_course_id uuid)
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_uid uuid := auth.uid();
begin
  if v_uid is null then
    raise exception 'Authentification requise' using errcode = '28000';
  end if;
  if not exists (select 1 from public.courses where id = p_course_id and status = 'published') then
    raise exception 'Formation indisponible' using errcode = 'P0002';
  end if;
  insert into public.enrollments (user_id, course_id)
  values (v_uid, p_course_id)
  on conflict (user_id, course_id) do nothing;
end;
$$;
