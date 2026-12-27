-- Lista de exclusión de comunicaciones comerciales de ENNEF (CAN-SPAM).
-- Sin políticas RLS para anon/authenticated: la tabla NO es accesible públicamente.
-- Solo el rol service_role (servidor) puede ejecutar las funciones; nunca expongas esa clave en el navegador.

create table if not exists public.email_suppressions (
  id                 uuid primary key default gen_random_uuid(),
  email              text not null,
  status             text not null default 'pending' check (status in ('pending', 'processed')),
  source             text not null default 'web',
  language           text,
  request_count      integer not null default 1,
  requested_at       timestamptz not null default now(),
  last_requested_at  timestamptz not null default now(),
  due_by             date not null,            -- máximo 10 días hábiles (lunes a viernes) desde la solicitud
  processed_at       timestamptz,
  constraint email_suppressions_email_normalized check (email = lower(btrim(email))),
  constraint email_suppressions_email_format check (email ~ '^[^[:space:]@]+@[^[:space:]@]+\.[^[:space:]@]+$' and length(email) <= 254),
  constraint email_suppressions_email_unique unique (email)
);

create table if not exists public.unsubscribe_rate_limits (
  id           bigint generated always as identity primary key,
  ip_hash      text not null,
  requested_at timestamptz not null default now()
);
create index if not exists unsubscribe_rate_limits_ip_time on public.unsubscribe_rate_limits (ip_hash, requested_at desc);
create index if not exists unsubscribe_rate_limits_time on public.unsubscribe_rate_limits (requested_at desc);

alter table public.email_suppressions enable row level security;
alter table public.unsubscribe_rate_limits enable row level security;
-- Sin políticas = acceso denegado a anon y authenticated. Revocamos además los privilegios de tabla.
revoke all on public.email_suppressions from public, anon, authenticated;
revoke all on public.unsubscribe_rate_limits from public, anon, authenticated;

-- Suma días hábiles (lunes a viernes). No considera feriados: es una cota conservadora.
create or replace function public.add_business_days(p_start date, p_days integer)
returns date language plpgsql immutable set search_path = '' as $$
declare d date := p_start; n integer := 0;
begin
  while n < p_days loop
    d := d + 1;
    if extract(isodow from d) < 6 then n := n + 1; end if;
  end loop;
  return d;
end $$;

-- Registra una solicitud de exclusión. Devuelve {"status": "created" | "exists" | "rate_limited" | "invalid"}.
create or replace function public.request_unsubscribe(p_email text, p_ip_hash text, p_source text default 'web', p_language text default null)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  v_email text := lower(btrim(coalesce(p_email, '')));
  v_ip_attempts integer;
  v_all_attempts integer;
  v_inserted boolean;
begin
  if v_email = '' or length(v_email) > 254 or v_email !~ '^[^[:space:]@]+@[^[:space:]@]+\.[^[:space:]@]+$' then
    return jsonb_build_object('status', 'invalid');
  end if;

  -- Limpieza oportunista y límites de frecuencia (por origen y global).
  delete from public.unsubscribe_rate_limits where requested_at < now() - interval '1 day';
  select count(*) into v_ip_attempts from public.unsubscribe_rate_limits
    where ip_hash = coalesce(p_ip_hash, '') and requested_at > now() - interval '1 hour';
  select count(*) into v_all_attempts from public.unsubscribe_rate_limits
    where requested_at > now() - interval '1 hour';
  if v_ip_attempts >= 5 or v_all_attempts >= 500 then
    return jsonb_build_object('status', 'rate_limited');
  end if;
  insert into public.unsubscribe_rate_limits (ip_hash) values (coalesce(p_ip_hash, ''));

  insert into public.email_suppressions (email, source, language, due_by)
  values (v_email, left(coalesce(p_source, 'web'), 40), left(p_language, 5), public.add_business_days(current_date, 10))
  on conflict (email) do update
    set request_count = public.email_suppressions.request_count + 1,
        last_requested_at = now()
  returning (xmax = 0) into v_inserted;

  return jsonb_build_object('status', case when v_inserted then 'created' else 'exists' end);
end $$;

-- Consulta previa a cada envío comercial: true si el correo NO debe recibir publicidad.
create or replace function public.is_suppressed(p_email text)
returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.email_suppressions where email = lower(btrim(p_email)));
$$;

revoke all on function public.request_unsubscribe(text, text, text, text) from public, anon, authenticated;
revoke all on function public.is_suppressed(text) from public, anon, authenticated;
revoke all on function public.add_business_days(date, integer) from public, anon, authenticated;
grant execute on function public.request_unsubscribe(text, text, text, text) to service_role;
grant execute on function public.is_suppressed(text) to service_role;
grant execute on function public.add_business_days(date, integer) to service_role;
grant select, update on public.email_suppressions to service_role;
