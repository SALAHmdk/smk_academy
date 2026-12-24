-- Synchronisation des abonnements Stripe : résiliation programmée, réactivation, renouvellement,
-- échec de paiement, doublons et événements en désordre. Tout est annulé (rollback).
-- Avant de lancer : select set_config('test.token', '<PAYMENTS_WEBHOOK_TOKEN>', false);
begin;
do $$
declare
  t text := current_setting('test.token');
  u uuid := (select id from auth.users order by created_at limit 1);
  r text;
  s public.subscriptions;
  e bigint := extract(epoch from now())::bigint;
  fin bigint := e + 30 * 86400;
  function_ok boolean;
  base jsonb;
begin
  base := jsonb_build_object('user_id', u, 'plan_id', 'premium_monthly', 'subscription_id', 'sub_TEST_sync',
    'customer_id', 'cus_TEST', 'current_period_end', fin);

  -- 1. création
  r := public.payments_apply_event(t, 'stripe', 'evt_t1:subscription', 'subscription',
    base || jsonb_build_object('status', 'active', 'cancel_at_period_end', false, 'event_created', e));
  assert r = 'subscription_synced', '1 création : ' || r;
  assert private.has_premium(u), '1 Premium attendu';

  -- 2. résiliation via le portail en facturation flexible (cancel_at, cancel_at_period_end = false)
  r := public.payments_apply_event(t, 'stripe', 'evt_t2:subscription', 'subscription',
    base || jsonb_build_object('status', 'active', 'cancel_at_period_end', false, 'cancel_at', fin,
      'canceled_at', e + 10, 'event_created', e + 10));
  select * into s from public.subscriptions where provider_subscription_id = 'sub_TEST_sync';
  assert s.cancel_at_period_end and s.cancel_at = to_timestamp(fin), '2 résiliation programmée non détectée';
  assert private.has_premium(u), '2 Premium conservé jusqu''à la fin de période';

  -- 3. même événement reçu deux fois
  r := public.payments_apply_event(t, 'stripe', 'evt_t2:subscription', 'subscription', base);
  assert r = 'duplicate', '3 doublon : ' || r;

  -- 4. ancien événement (création) livré en retard : ignoré
  r := public.payments_apply_event(t, 'stripe', 'evt_t0:subscription', 'subscription',
    base || jsonb_build_object('status', 'active', 'cancel_at_period_end', false, 'event_created', e - 5));
  assert r = 'stale_ignored', '4 désordre : ' || r;
  select * into s from public.subscriptions where provider_subscription_id = 'sub_TEST_sync';
  assert s.cancel_at is not null, '4 la résiliation a été écrasée';

  -- 5. réactivation (« Ne pas résilier »)
  r := public.payments_apply_event(t, 'stripe', 'evt_t5:subscription', 'subscription',
    base || jsonb_build_object('status', 'active', 'cancel_at_period_end', false, 'cancel_at', null, 'event_created', e + 20));
  select * into s from public.subscriptions where provider_subscription_id = 'sub_TEST_sync';
  assert not s.cancel_at_period_end and s.cancel_at is null, '5 réactivation non prise en compte';

  -- 6. renouvellement : nouvelle fin de période
  r := public.payments_apply_event(t, 'stripe', 'evt_t6:subscription', 'subscription',
    base || jsonb_build_object('status', 'active', 'current_period_end', fin + 30 * 86400, 'event_created', e + 30));
  select * into s from public.subscriptions where provider_subscription_id = 'sub_TEST_sync';
  assert s.current_period_end = to_timestamp(fin + 30 * 86400), '6 renouvellement';

  -- 7. échec de paiement : past_due garde l'accès pendant les relances Stripe
  r := public.payments_apply_event(t, 'stripe', 'evt_t7:subscription', 'subscription',
    base || jsonb_build_object('status', 'past_due', 'current_period_end', fin + 30 * 86400, 'event_created', e + 40));
  assert private.has_premium(u), '7 past_due doit garder l''accès';
  r := public.payments_apply_event(t, 'stripe', 'evt_t7b:payment', 'payment', jsonb_build_object('user_id', u,
    'plan_id', 'premium_monthly', 'ref', 'in_TEST_fail', 'subscription_id', 'sub_TEST_sync', 'amount_cents', 100,
    'currency', 'eur', 'status', 'failed'));
  assert r = 'payment_recorded', '7 paiement échoué : ' || r;

  -- 8. fin effective (subscription.deleted) : retour à Free, progression intacte
  function_ok := exists (select 1 from public.premium_grants g where g.user_id = u and g.revoked_at is null
    and (g.ends_at is null or g.ends_at > now()))
    or exists (select 1 from public.subscriptions x where x.user_id = u and x.provider_subscription_id <> 'sub_TEST_sync'
      and x.status in ('active','trialing','past_due') and x.current_period_end > now());
  r := public.payments_apply_event(t, 'stripe', 'evt_t8:subscription', 'subscription',
    base || jsonb_build_object('status', 'canceled', 'event_created', e + 50));
  assert private.has_premium(u) = function_ok, '8 Premium doit tomber (hors autre accès)';

  -- 9. mauvais jeton refusé
  begin
    perform public.payments_apply_event('faux', 'stripe', 'evt_t9:subscription', 'subscription', base);
    raise exception 'ECHEC 9 : jeton invalide accepté';
  exception when insufficient_privilege then null;
  end;
  raise notice 'subscription_sync : 9 scénarios OK';
end $$;
rollback;
