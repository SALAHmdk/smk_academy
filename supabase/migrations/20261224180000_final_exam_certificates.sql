-- Examen final et attestation de réussite (avantage SMK Premium).
-- 20 questions tirées au hasard parmi les quiz de la formation, 45 minutes, réussite à 14/20,
-- note calculée uniquement en base ; attestation vérifiable publiquement par son code.

create table public.exam_attempts (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users (id) on delete cascade,
  course_id uuid not null references public.courses (id) on delete cascade,
  question_ids uuid[] not null,
  started_at timestamptz not null default now(),
  submitted_at timestamptz,
  score_20 numeric(4, 2) check (score_20 between 0 and 20),
  passed boolean,
  corrections jsonb,
  certificate_code text unique check (certificate_code ~ '^[A-Z0-9]{10}$')
);
create index exam_attempts_user_idx on public.exam_attempts (user_id, course_id, started_at desc);
create index exam_attempts_course_idx on public.exam_attempts (course_id);

alter table public.exam_attempts enable row level security;
revoke all on public.exam_attempts from anon, authenticated;
grant select on public.exam_attempts to authenticated;
create policy "exam_attempts: lecture du titulaire" on public.exam_attempts for select to authenticated
  using (user_id = (select auth.uid()));

-- Démarre un examen : réservé à Premium, 3 tentatives par 24 h, questions sans corrigés.
create or replace function public.start_final_exam(p_course_id uuid)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  v_uid uuid := auth.uid();
  v_ids uuid[];
  v_id uuid;
begin
  if v_uid is null then raise exception 'Authentification requise' using errcode = '28000'; end if;
  if not exists (select 1 from public.courses where id = p_course_id and status = 'published') then
    raise exception 'Formation indisponible' using errcode = 'P0002';
  end if;
  if not private.has_premium(v_uid) then
    raise exception 'Examen réservé à SMK Premium' using errcode = '42501';
  end if;
  if (select count(*) from public.exam_attempts where user_id = v_uid and course_id = p_course_id
      and started_at > now() - interval '24 hours') >= 3 then
    raise exception 'Trois tentatives par jour au maximum' using errcode = '54000';
  end if;
  select array_agg(id) into v_ids from (
    select qq.id from public.quiz_questions qq
    join public.quizzes q on q.id = qq.quiz_id
    join public.modules m on m.id = q.module_id
    where m.course_id = p_course_id and m.status = 'published'
    order by random() limit 20) t;
  if coalesce(cardinality(v_ids), 0) < 5 then
    raise exception 'Examen pas encore disponible pour cette formation' using errcode = 'P0002';
  end if;
  insert into public.exam_attempts (user_id, course_id, question_ids) values (v_uid, p_course_id, v_ids)
  returning id into v_id;
  return jsonb_build_object('id', v_id);
end;
$$;

-- Questions d'une tentative en cours (énoncés et options uniquement).
create or replace function public.exam_questions(p_attempt_id uuid)
returns jsonb language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'id', qq.id, 'kind', qq.kind, 'prompt', qq.prompt, 'code', qq.code, 'points', qq.points,
    'options', (select jsonb_agg(jsonb_build_object('id', o.id, 'label', o.label) order by o.position)
                from public.quiz_options o where o.question_id = qq.id)) order by u.ord), '[]'::jsonb)
  from public.exam_attempts a
  cross join lateral unnest(a.question_ids) with ordinality u(qid, ord)
  join public.quiz_questions qq on qq.id = u.qid
  where a.id = p_attempt_id and a.user_id = (select auth.uid()) and a.submitted_at is null;
$$;

-- Correction : délai de 45 min (+2 min de marge réseau), une seule soumission.
create or replace function public.submit_final_exam(p_attempt_id uuid, p_answers jsonb)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  v_uid uuid := auth.uid();
  v_a public.exam_attempts;
  v_points numeric := 0;
  v_max numeric := 0;
  v_score numeric;
  v_corr jsonb := '[]'::jsonb;
  v_sel uuid[];
  v_ok boolean;
  v_code text;
  r record;
begin
  if p_answers is null or jsonb_typeof(p_answers) <> 'object' then
    raise exception 'Format de réponses invalide' using errcode = '22023';
  end if;
  select * into v_a from public.exam_attempts where id = p_attempt_id and user_id = v_uid for update;
  if not found or v_a.submitted_at is not null then
    raise exception 'Examen introuvable ou déjà corrigé' using errcode = 'P0002';
  end if;
  for r in
    select qq.id, qq.points, k.correct_option_ids
    from unnest(v_a.question_ids) with ordinality u(qid, ord)
    join public.quiz_questions qq on qq.id = u.qid
    join private.quiz_answer_keys k on k.question_id = qq.id
    order by u.ord
  loop
    v_sel := array(select distinct o.id from jsonb_array_elements_text(
               case when jsonb_typeof(p_answers -> r.id::text) = 'array' then p_answers -> r.id::text else '[]'::jsonb end) a(val)
             join public.quiz_options o on o.question_id = r.id and o.id::text = a.val);
    v_ok := now() <= v_a.started_at + interval '47 minutes' and cardinality(v_sel) > 0
            and v_sel <@ r.correct_option_ids and r.correct_option_ids <@ v_sel;
    v_max := v_max + r.points;
    if v_ok then v_points := v_points + r.points; end if;
    v_corr := v_corr || jsonb_build_object('question_id', r.id, 'correct', v_ok);
  end loop;
  v_score := round(20 * v_points / nullif(v_max, 0), 2);
  if v_score >= 14 then
    v_code := upper(substr(encode(extensions.gen_random_bytes(8), 'hex'), 1, 10));
  end if;
  update public.exam_attempts set submitted_at = now(), score_20 = coalesce(v_score, 0),
    passed = coalesce(v_score, 0) >= 14, corrections = v_corr, certificate_code = v_code
  where id = v_a.id;
  return jsonb_build_object('id', v_a.id, 'score_20', coalesce(v_score, 0), 'passed', coalesce(v_score, 0) >= 14,
    'late', now() > v_a.started_at + interval '47 minutes');
end;
$$;

-- Vérification publique d'une attestation (nom, formation, date, note).
create or replace function public.verify_certificate(p_code text)
returns jsonb language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('name', coalesce(nullif(p.full_name, ''), 'Apprenant SMK Academy'),
    'course', c.title, 'level', c.level, 'duration_minutes', c.duration_minutes,
    'date', a.submitted_at, 'score_20', a.score_20, 'code', a.certificate_code)
  from public.exam_attempts a
  join public.courses c on c.id = a.course_id
  left join public.profiles p on p.id = a.user_id
  where a.certificate_code = upper(left(p_code, 10)) and a.passed;
$$;

revoke execute on function public.start_final_exam(uuid) from public, anon;
revoke execute on function public.exam_questions(uuid) from public, anon;
revoke execute on function public.submit_final_exam(uuid, jsonb) from public, anon;
revoke execute on function public.verify_certificate(text) from public;
grant execute on function public.start_final_exam(uuid) to authenticated;
grant execute on function public.exam_questions(uuid) to authenticated;
grant execute on function public.submit_final_exam(uuid, jsonb) to authenticated;
grant execute on function public.verify_certificate(text) to anon, authenticated;
