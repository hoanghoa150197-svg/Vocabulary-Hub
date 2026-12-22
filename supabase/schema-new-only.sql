-- ONLY if both shared table and RPC are absent. Otherwise stop and inspect existing schema.
begin;
do $$ begin
 if to_regclass('public.ecosystem_app_data') is not null or exists(select 1 from pg_proc p join pg_namespace n on n.oid=p.pronamespace where n.nspname='public' and p.proname='ecosystem_save_cas') then
 raise exception 'Existing shared schema: do not replace; inspect schema-check.sql'; end if;
end $$;
create table public.ecosystem_app_data(user_id uuid not null references auth.users(id) on delete cascade, app_id text not null, data jsonb not null, revision bigint not null default 1, primary key(user_id,app_id));
alter table public.ecosystem_app_data enable row level security;
create policy ecosystem_read on public.ecosystem_app_data for select to authenticated using (user_id=auth.uid());
-- RPC exclusively performs writes; no direct client writes for this new schema.
revoke all on public.ecosystem_app_data from anon,authenticated;
grant select on public.ecosystem_app_data to authenticated;
create function public.ecosystem_save_cas(p_app_id text,p_expected_revision bigint,p_data jsonb) returns jsonb language plpgsql security definer set search_path='' as $$
declare u uuid:=auth.uid(); r bigint;
begin
 if u is null or p_app_id is null or p_expected_revision is null or p_data is null then raise exception 'Invalid request'; end if;
 if p_expected_revision=0 then
 insert into public.ecosystem_app_data(user_id,app_id,data,revision) values(u,p_app_id,p_data,1) on conflict(user_id,app_id) do nothing returning revision into r;
 else
 update public.ecosystem_app_data set data=p_data,revision=revision+1 where user_id=u and app_id=p_app_id and revision=p_expected_revision returning revision into r;
 end if;
 return jsonb_build_object('ok',r is not null,'revision',r);
end $$;
revoke all on function public.ecosystem_save_cas(text,bigint,jsonb) from public,anon;
grant execute on function public.ecosystem_save_cas(text,bigint,jsonb) to authenticated;
notify pgrst,'reload schema';
commit;
