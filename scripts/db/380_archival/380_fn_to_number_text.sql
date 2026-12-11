CREATE OR REPLACE FUNCTION public.to_number(s text)
 RETURNS numeric
 LANGUAGE sql
 IMMUTABLE
AS $function$ SELECT s::numeric $function$

