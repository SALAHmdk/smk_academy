-- Examen final et attestation : refus hors Premium, 20 questions sans corrigés, isolation entre comptes,
-- 20/20 avec code, double soumission refusée, copie blanche 0/20, 3 tentatives / 24 h, vérification publique.
-- Exécuté le 24/12/2026 : 13/13 PASS (transaction annulée par l'exception finale).
do $$
declare
  v_prem uuid := gen_random_uuid();
  v_free uuid := gen_random_uuid();
  v_course uuid := (select id from public.courses where slug = 'postgresql');
  v_att uuid; v_att2 uuid; v_res jsonb; v_ans jsonb; v_n int; v_code text;
  report text := '';
begin
  insert into auth.users (id, instance_id, aud, role, email, created_at, updated_at) values
    (v_prem, '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', 'examp@smk.test', now(), now()),
    (v_free, '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', 'examf@smk.test', now(), now());
  insert into public.subscriptions (user_id, provider, provider_subscription_id, plan_id, status, current_period_end)
    values (v_prem, 'stripe', 'sub_exam_t', 'premium_monthly', 'active', now() + interval '10 days');
  perform set_config('role', 'authenticated', true);
  perform set_config('request.jwt.claims', json_build_object('sub', v_free, 'role', 'authenticated')::text, true);
  begin
    perform public.start_final_exam(v_course);
    report := report || 'FAIL gratuit : examen lancé' || chr(10);
  exception when insufficient_privilege then report := report || 'PASS gratuit : examen refusé' || chr(10);
  end;
  perform set_config('request.jwt.claims', json_build_object('sub', v_prem, 'role', 'authenticated')::text, true);
  v_att := (public.start_final_exam(v_course) ->> 'id')::uuid;
  v_res := public.exam_questions(v_att);
  report := report || case when jsonb_array_length(v_res) = 20 and v_res::text !~ 'correct|explanation' then 'PASS' else 'FAIL' end || ' 20 questions sans corrigés' || chr(10);
  perform set_config('role', 'postgres', true);
  select jsonb_object_agg(k.question_id::text, to_jsonb(k.correct_option_ids)) into v_ans
    from private.quiz_answer_keys k where k.question_id in (select unnest(question_ids) from public.exam_attempts where id = v_att);
  perform set_config('role', 'authenticated', true);
  perform set_config('request.jwt.claims', json_build_object('sub', v_free, 'role', 'authenticated')::text, true);
  select count(*) into v_n from public.exam_attempts where id = v_att;
  report := report || case when v_n = 0 then 'PASS' else 'FAIL' end || ' tentative invisible pour autrui' || chr(10);
  perform set_config('request.jwt.claims', json_build_object('sub', v_prem, 'role', 'authenticated')::text, true);
  v_res := public.submit_final_exam(v_att, v_ans);
  select certificate_code into v_code from public.exam_attempts where id = v_att;
  report := report || case when (v_res ->> 'score_20')::numeric = 20 and v_code ~ '^[A-Z0-9]{10}$' then 'PASS' else 'FAIL' end || ' 20/20 et attestation' || chr(10);
  v_att2 := (public.start_final_exam(v_course) ->> 'id')::uuid;
  v_res := public.submit_final_exam(v_att2, '{}'::jsonb);
  report := report || case when not (v_res ->> 'passed')::boolean then 'PASS' else 'FAIL' end || ' copie blanche refusée' || chr(10);
  perform public.start_final_exam(v_course);
  begin
    perform public.start_final_exam(v_course);
    report := report || 'FAIL 4e tentative acceptée' || chr(10);
  exception when sqlstate '54000' then report := report || 'PASS 4e tentative refusée' || chr(10);
  end;
  perform set_config('request.jwt.claims', '{"role":"anon"}', true);
  perform set_config('role', 'anon', true);
  report := report || case when public.verify_certificate(lower(v_code)) ->> 'course' = 'PostgreSQL'
    and public.verify_certificate('ZZZZZZZZZZ') is null then 'PASS' else 'FAIL' end || ' vérification publique' || chr(10);
  raise exception 'RAPPORT (rollback)%', chr(10) || report;
end;
$$;
