-- Additive migration only. Does not alter ecosystem_app_data or its RPC.
begin;
create table public.vh_share_links (
 id uuid primary key default gen_random_uuid(), owner_id uuid not null references auth.users(id) on delete cascade,
 lesson_id text not null, token text not null unique check(token ~ '^[a-f0-9]{64}$'),
 status text not null check(status in ('active','paused','revoked')), mode text not null check(mode in ('both','words','collocations')),
 created_at timestamptz not null default now()
);
create unique index vh_share_one_live on public.vh_share_links(owner_id,lesson_id) where status in ('active','paused');
alter table public.vh_share_links enable row level security;
revoke all on public.vh_share_links from public,anon,authenticated;
grant select,insert,update on public.vh_share_links to service_role;
create function public.vh_share_replace(p_owner uuid,p_lesson text,p_token text,p_mode text,p_rotate boolean) returns jsonb language plpgsql security invoker set search_path='' as $$
declare r public.vh_share_links%rowtype;
begin
 perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(p_owner::text||':'||p_lesson,0));
 select * into r from public.vh_share_links where owner_id=p_owner and lesson_id=p_lesson and status in ('active','paused') for update;
 if found and not p_rotate then return jsonb_build_object('id',r.id,'token',r.token,'status',r.status,'mode',r.mode); end if;
 update public.vh_share_links set status='revoked' where owner_id=p_owner and lesson_id=p_lesson and status in ('active','paused');
 insert into public.vh_share_links(owner_id,lesson_id,token,status,mode) values(p_owner,p_lesson,p_token,'active',p_mode) returning * into r;
 return jsonb_build_object('id',r.id,'token',r.token,'status',r.status,'mode',r.mode);
end $$;
revoke all on function public.vh_share_replace(uuid,text,text,text,boolean) from public,anon,authenticated;
grant execute on function public.vh_share_replace(uuid,text,text,text,boolean) to service_role;
notify pgrst,'reload schema';
commit;
