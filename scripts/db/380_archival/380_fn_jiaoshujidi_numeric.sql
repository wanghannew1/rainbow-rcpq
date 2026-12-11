CREATE OR REPLACE FUNCTION public."fun_缴费基数"(prm_bx text, prm_aae002 text, prm_aaa100 text, prm_js numeric)
 RETURNS text
 LANGUAGE sql
 IMMUTABLE
AS $function$
  SELECT public.fun_缴费基数(prm_bx, prm_aae002, prm_aaa100, prm_js::text)
$function$

