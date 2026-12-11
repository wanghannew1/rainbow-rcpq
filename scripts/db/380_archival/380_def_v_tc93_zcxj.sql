 SELECT aac002,
    aac003,
    aae005,
    aae002,
    COALESCE(sum(atc93m), 0::numeric) AS atc93m,
    COALESCE(sum(atc93k), 0::numeric) AS atc93k,
    COALESCE(sum(atc93aa), 0::numeric) - COALESCE(sum(atc93k), 0::numeric) AS atc933,
    COALESCE(sum(atc93c), 0::numeric) - COALESCE(sum(atc93k), 0::numeric) + COALESCE(sum(atc93ac), 0::numeric) AS atc93c,
    COALESCE(sum(atc93d), 0::numeric) - COALESCE(sum(atc93ac), 0::numeric) AS atc93d,
    COALESCE(sum(baa001), 0::numeric) AS baa001,
    COALESCE(sum(baa002), 0::numeric) AS baa002,
    COALESCE(sum(baa003), 0::numeric) AS baa003,
    COALESCE(sum(caa002), 0::numeric) AS caa002,
    COALESCE(sum(baa300), 0::numeric) AS baa100,
    COALESCE(sum(baa101), 0::numeric) + COALESCE(sum(baa102), 0::numeric) + COALESCE(sum(baa103), 0::numeric) AS baa200,
    COALESCE(sum(caa102), 0::numeric) AS caa200,
    COALESCE(sum(atc93s), 0::numeric) AS atc93s
   FROM v_tb93_tc93_zcxj t
  WHERE atb90y::text = '1'::text AND atc8g0 > 0 AND aae002 > '201812'::numeric
  GROUP BY aac002, aac003, aae005, aae002;
