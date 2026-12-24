-- Résiliation Stripe : en facturation « flexible », le portail fixe cancel_at (date) et laisse
-- cancel_at_period_end à false. On stocke les deux, et on ignore les événements plus anciens
-- que le dernier appliqué (Stripe ne garantit pas l'ordre de livraison).
alter table public.subscriptions
  add column if not exists cancel_at timestamptz,
  add column if not exists canceled_at timestamptz,
  add column if not exists last_event_at timestamptz;

create or replace function public.payments_apply_event(
  p_token text, p_provider text, p_event_id text, p_type text, p_data jsonb)
returns text
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_hash text;
  v_user uuid := nullif(p_data ->> 'user_id', '')::uuid;
  v_plan text := nullif(p_data ->> 'plan_id', '');
  v_event_at timestamptz := to_timestamp(nullif(p_data ->> 'event_created', '')::bigint);
  v_cancel_at timestamptz := to_timestamp(nullif(p_data ->> 'cancel_at', '')::bigint);
  v_rows integer;
begin
  select sha256_hex into v_hash from private.app_secrets where name = 'payments_webhook';
  if v_hash is null or p_token is null
     or encode(extensions.digest(p_token, 'sha256'), 'hex') <> v_hash then
    raise exception 'Jeton de webhook invalide' using errcode = '42501';
  end if;
  if p_provider not in ('stripe', 'paypal') then
    raise exception 'Fournisseur inconnu' using errcode = '22023';
  end if;
  if coalesce((p_data ->> 'livemode')::boolean, false) then
    raise exception 'Paiements réels refusés : la plateforme est en mode test' using errcode = '42501';
  end if;
  if v_plan is not null and not exists (select 1 from public.plans where id = v_plan) then
    v_plan := null;
  end if;

  insert into private.webhook_events (provider, event_id, event_type) values (p_provider, p_event_id, p_type)
  on conflict do nothing;
  if not found then
    return 'duplicate';
  end if;

  if p_type = 'subscription' then
    if v_user is null then
      return 'ignored';
    end if;
    insert into public.subscriptions as s (user_id, provider, provider_subscription_id, provider_customer_id,
      plan_id, status, current_period_end, cancel_at_period_end, cancel_at, canceled_at, last_event_at)
    values (v_user, p_provider, p_data ->> 'subscription_id', p_data ->> 'customer_id', v_plan,
      p_data ->> 'status', to_timestamp((p_data ->> 'current_period_end')::bigint),
      coalesce((p_data ->> 'cancel_at_period_end')::boolean, false) or v_cancel_at is not null,
      v_cancel_at, to_timestamp(nullif(p_data ->> 'canceled_at', '')::bigint), v_event_at)
    on conflict (provider, provider_subscription_id) do update set
      status = excluded.status,
      plan_id = coalesce(excluded.plan_id, s.plan_id),
      provider_customer_id = coalesce(excluded.provider_customer_id, s.provider_customer_id),
      current_period_end = coalesce(excluded.current_period_end, s.current_period_end),
      cancel_at_period_end = excluded.cancel_at_period_end,
      cancel_at = excluded.cancel_at,
      canceled_at = excluded.canceled_at,
      last_event_at = coalesce(excluded.last_event_at, s.last_event_at),
      updated_at = now()
    where s.last_event_at is null or excluded.last_event_at is null or excluded.last_event_at >= s.last_event_at;
    get diagnostics v_rows = row_count;
    return case when v_rows = 0 then 'stale_ignored' else 'subscription_synced' end;
  elsif p_type = 'payment' then
    insert into public.payments (user_id, provider, provider_ref, provider_subscription_id, plan_id,
      amount_cents, currency, status, livemode)
    values (v_user, p_provider, p_data ->> 'ref', p_data ->> 'subscription_id', v_plan,
      (p_data ->> 'amount_cents')::integer, coalesce(p_data ->> 'currency', 'eur'), p_data ->> 'status', false)
    on conflict (provider, provider_ref) do update set status = excluded.status;
    return 'payment_recorded';
  end if;
  return 'ignored';
end;
$$;
revoke execute on function public.payments_apply_event(text, text, text, text, jsonb) from public;
grant execute on function public.payments_apply_event(text, text, text, text, jsonb) to anon, authenticated;

create or replace function public.my_access()
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_uid uuid := auth.uid();
  v_until timestamptz;
begin
  if v_uid is null then
    return jsonb_build_object('premium', false);
  end if;
  v_until := private.premium_until(v_uid);
  return jsonb_build_object(
    'premium', v_until is not null,
    'unlimited', v_until = 'infinity'::timestamptz,
    'until', case when v_until is null or v_until = 'infinity'::timestamptz then null else v_until end,
    'subscription', (
      select jsonb_build_object('plan_id', s.plan_id, 'status', s.status,
        'current_period_end', s.current_period_end, 'cancel_at_period_end', s.cancel_at_period_end,
        'cancel_at', s.cancel_at, 'provider', s.provider)
      from public.subscriptions s where s.user_id = v_uid
      order by s.current_period_end desc nulls last limit 1)
  );
end;
$$;
revoke execute on function public.my_access() from public;
grant execute on function public.my_access() to anon, authenticated;
