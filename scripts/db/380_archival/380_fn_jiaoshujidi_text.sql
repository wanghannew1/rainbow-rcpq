CREATE OR REPLACE FUNCTION public."fun_缴费基数"(prm_bx text, prm_aae002 text, prm_aaa100 text, prm_js text)
 RETURNS text
 LANGUAGE plpgsql
 IMMUTABLE
AS $function$
DECLARE
  v_cat text; r_aa981 text; r_lo numeric := 0; r_hi numeric; v_found boolean := false;
BEGIN
  v_cat := CASE prm_bx
             WHEN '1' THEN '1'
             WHEN '2' THEN CASE WHEN substr(prm_aaa100, 3, 2) = '99' THEN '3' ELSE '5' END
             WHEN '3' THEN CASE WHEN substr(prm_aaa100, 3, 2) = '99' THEN '2' ELSE '4' END
             WHEN '4' THEN CASE WHEN substr(prm_aaa100, 3, 2) = '99' THEN '6' ELSE '7' END
           END;
  IF v_cat IS NULL THEN RETURN prm_js; END IF;
  BEGIN
    SELECT aaa985, aaa986 INTO r_lo, r_hi
    FROM aa98
    WHERE aaa981 = v_cat AND aaa987 <= prm_aae002::numeric AND aaa988 >= prm_aae002::numeric;
    v_found := true;
  EXCEPTION WHEN OTHERS THEN
    r_lo := 0; v_found := false;
  END;
  IF NOT v_found THEN RETURN prm_js; END IF;
  IF prm_js::numeric < r_lo THEN RETURN r_lo::text; END IF;
  IF prm_js::numeric > r_hi THEN RETURN r_hi::text; END IF;
  RETURN prm_js;
END $function$

