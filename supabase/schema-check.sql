-- Read-only: run first, no database changes.
select column_name,data_type from information_schema.columns where table_schema='public' and table_name='ecosystem_app_data' order by ordinal_position;
select p.oid::regprocedure as signature, pg_get_function_result(p.oid) as result_type, p.prosecdef as security_definer from pg_proc p join pg_namespace n on n.oid=p.pronamespace where n.nspname='public' and p.proname='ecosystem_save_cas';
select policyname,cmd,roles,qual,with_check from pg_policies where schemaname='public' and tablename='ecosystem_app_data';
select relrowsecurity from pg_class where oid=to_regclass('public.ecosystem_app_data');
