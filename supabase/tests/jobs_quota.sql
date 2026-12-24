-- Quota d'offres d'emploi et modules de découverte : compte gratuit, Premium actif, Premium en fin
-- d'abonnement (résiliation programmée), visiteur. Rapport renvoyé par une exception (rollback).
do $$
declare
  v_free uuid := gen_random_uuid();
  v_prem uuid := gen_random_uuid();
  v_end uuid := gen_random_uuid();
  v_job uuid;
  v_res jsonb;
  v_n int;
  i int;
  report text := '';
begin
  insert into auth.users (id, instance_id, aud, role, email, created_at, updated_at) values
    (v_free, '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', 'free@smk.test', now(), now()),
    (v_prem, '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', 'prem@smk.test', now(), now()),
    (v_end, '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', 'end@smk.test', now(), now());
  insert into public.subscriptions (user_id, provider, provider_subscription_id, plan_id, status, current_period_end, cancel_at_period_end, cancel_at) values
    (v_prem, 'stripe', 'sub_q_prem', 'premium_monthly', 'active', now() + interval '20 days', false, null),
    (v_end, 'stripe', 'sub_q_end', 'premium_monthly', 'active', now() + interval '3 days', true, now() + interval '3 days');
  update public.job_sources set metered = true where source = 'arbeitnow';
  update public.app_settings set value = '3' where key = 'jobs_free_daily_limit';

  -- Visiteur : aperçu seulement
  perform set_config('request.jwt.claims', '{"role":"anon"}', true);
  perform set_config('role', 'anon', true);
  select count(*) into v_n from public.jobs_search() where url is not null;
  report := report || case when v_n = 0 then 'PASS' else 'FAIL' end || ' visiteur : aucune URL exposée' || chr(10);
  begin
    perform url from public.jobs limit 1;
    report := report || 'FAIL visiteur : colonne url lisible directement' || chr(10);
  exception when insufficient_privilege then report := report || 'PASS visiteur : colonne url illisible en direct' || chr(10);
  end;
  v_res := public.job_open((select id from public.jobs limit 1));
  report := report || case when v_res ->> 'status' = 'login' then 'PASS' else 'FAIL' end || ' visiteur : connexion demandée' || chr(10);

  -- Compte gratuit : 3 offres distinctes, la 4e est refusée, rouvrir une offre ne coûte rien
  perform set_config('request.jwt.claims', json_build_object('sub', v_free, 'role', 'authenticated')::text, true);
  perform set_config('role', 'authenticated', true);
  for v_job in select id from public.jobs where source = 'arbeitnow' order by published_at desc limit 3 loop
    v_res := public.job_open(v_job);
  end loop;
  v_res := public.job_open(v_job);  -- même offre, rouverte
  report := report || case when v_res ->> 'status' = 'ok' then 'PASS' else 'FAIL' end || ' gratuit : offre déjà ouverte toujours accessible' || chr(10);
  v_res := public.jobs_quota();
  report := report || case when (v_res ->> 'used')::int = 3 then 'PASS' else 'FAIL' end || ' gratuit : 3 consultations comptées (' || (v_res ->> 'used') || ')' || chr(10);
  v_res := public.job_open((select id from public.jobs where source = 'arbeitnow' order by published_at desc offset 5 limit 1));
  report := report || case when v_res ->> 'status' = 'limit' and v_res -> 'job' is null then 'PASS' else 'FAIL' end || ' gratuit : 4e offre refusée sans détails' || chr(10);
  select count(*) into v_n from public.jobs_search() where unlocked;
  report := report || case when v_n = 3 then 'PASS' else 'FAIL' end || ' gratuit : 3 offres débloquées dans la liste (' || v_n || ')' || chr(10);
  begin
    insert into private.job_views (user_id, job_id) values (v_free, v_job);
    report := report || 'FAIL gratuit : écriture directe des consultations' || chr(10);
  exception when insufficient_privilege then report := report || 'PASS gratuit : consultations non modifiables' || chr(10);
  end;
  begin
    perform public.admin_set_jobs_settings(1000, '{}');
    report := report || 'FAIL gratuit : quota modifiable' || chr(10);
  exception when insufficient_privilege then report := report || 'PASS gratuit : quota réservé aux admins' || chr(10);
  end;
  select count(*) into v_n from public.modules m join public.courses c on c.id = m.course_id
    where c.slug = 'postgresql' and private.module_is_public(m.id);
  report := report || case when v_n = 1 then 'PASS' else 'FAIL' end || ' gratuit : 1 module de découverte PostgreSQL (' || v_n || ')' || chr(10);
  select count(*) into v_n from public.modules m join public.courses c on c.id = m.course_id
    where c.slug = 'llm' and private.module_is_public(m.id);
  report := report || case when v_n = 5 then 'PASS' else 'FAIL' end || ' gratuit : LLM entièrement gratuit (' || v_n || ')' || chr(10);

  -- Premium actif et Premium en fin d'abonnement : illimité, tous les modules
  foreach v_job in array array[v_prem, v_end] loop
    perform set_config('request.jwt.claims', json_build_object('sub', v_job, 'role', 'authenticated')::text, true);
    for i in 1..5 loop
      v_res := public.job_open((select id from public.jobs where source = 'arbeitnow' order by published_at desc offset i limit 1));
      exit when v_res ->> 'status' <> 'ok';
    end loop;
    select count(*) into v_n from public.modules m join public.courses c on c.id = m.course_id
      where c.slug = 'postgresql' and private.module_is_public(m.id);
    report := report || case when v_res ->> 'status' = 'ok' and v_n = 5 then 'PASS' else 'FAIL' end
      || case when v_job = v_prem then ' Premium actif' else ' Premium résilié (fin dans 3 jours)' end
      || ' : offres illimitées et 5 modules' || chr(10);
  end loop;

  -- Source non soumise au quota : tout reste gratuit
  reset role;
  update public.job_sources set metered = false;
  set local role authenticated;
  perform set_config('request.jwt.claims', json_build_object('sub', v_free, 'role', 'authenticated')::text, true);
  v_res := public.job_open((select id from public.jobs order by published_at desc offset 7 limit 1));
  report := report || case when v_res ->> 'status' = 'ok' then 'PASS' else 'FAIL' end || ' source gratuite : pas de quota' || chr(10);

  raise exception 'RAPPORT (rollback)%', chr(10) || report;
end;
$$;
