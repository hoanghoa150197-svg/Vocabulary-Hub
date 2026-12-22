-- V0.11: read-only inspection; no user data, no writes, no migrations.
begin transaction read only;
select current_database() as database_name, current_setting('server_version') as server_version;
select x.name, to_regclass('public.'||x.name) is not null as exists
from (values ('ecosystem_app_data'),('vh_share_links')) x(name);
select table_name,column_name,data_type,is_nullable from information_schema.columns
where table_schema='public' and table_name in ('ecosystem_app_data','vh_share_links') order by table_name,ordinal_position;
select c.relname, c.relrowsecurity, c.relforcerowsecurity
from pg_class c join pg_namespace n on n.oid=c.relnamespace
where n.nspname='public' and c.relname in ('ecosystem_app_data','vh_share_links');
select tablename,indexname,indexdef from pg_indexes where schemaname='public' and tablename in ('ecosystem_app_data','vh_share_links');
select tablename,policyname,roles,cmd,qual,with_check from pg_policies where schemaname='public' and tablename in ('ecosystem_app_data','vh_share_links');
select c.relname as table_name, r.rolname as role_name,
 has_table_privilege(r.oid,c.oid,'SELECT') as can_select,
 has_table_privilege(r.oid,c.oid,'INSERT') as can_insert,
 has_table_privilege(r.oid,c.oid,'UPDATE') as can_update,
 has_table_privilege(r.oid,c.oid,'DELETE') as can_delete
from pg_class c join pg_namespace n on n.oid=c.relnamespace cross join pg_roles r
where n.nspname='public' and c.relname in ('ecosystem_app_data','vh_share_links') and r.rolname in ('anon','authenticated','service_role') order by c.relname,r.rolname;
select p.oid::regprocedure as signature, pg_get_function_result(p.oid) as result_type, p.prosecdef as security_definer, p.proconfig as settings,
 r.rolname as role_name, has_function_privilege(r.oid,p.oid,'EXECUTE') as can_execute
from pg_proc p join pg_namespace n on n.oid=p.pronamespace cross join pg_roles r
where n.nspname='public' and p.proname in ('ecosystem_save_cas','vh_share_replace') and r.rolname in ('anon','authenticated','service_role') order by signature,role_name;
rollback;
