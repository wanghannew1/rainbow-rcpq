CREATE OR REPLACE FUNCTION public.to_char(n numeric)
 RETURNS text
 LANGUAGE sql
 IMMUTABLE
AS $function$ SELECT n::text $function$

