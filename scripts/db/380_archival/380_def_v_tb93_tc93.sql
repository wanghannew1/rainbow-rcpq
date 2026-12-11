 SELECT tc93.atc930,
    tc93.atb930,
    tc93.aab004,
    tc93.atc931,
    tc93.atc932,
    tc93.atc937,
    tc93.atb931,
    tc93.aac002,
    tc93.aac003,
    ( SELECT ac01.bbb001
           FROM ac01
          WHERE ac01.aac001 = tc93.aac001) AS bbb001,
    tc93.bbb002,
    tc93.atb90a,
    tc93.atb90z,
    tc93.atc93x,
    tc93.atc933,
    tc93.atc934,
    tc93.atc935,
    tc93.atc936,
    tc93.atc93k,
    tc93.atc93l,
    tc93.atc93m,
    tc93.atc93y,
    tc93.atc93aa,
    tc93.atc93ab,
    tc93.atc93d,
    tc93.atc93ac,
    tc93.atc93ad,
    tc93.atc93c,
    tc93.atc93g,
    tc93.atc93n,
    tc93.atc93p,
    tc93.atc93s,
    tc93.atc93t,
    tc93.atc93u,
    tc93.atc93v,
    tc93.atc93w,
    tc93.aae114,
    tc93.aae111,
    tc93.aae117,
    tc93.aae136,
    tc93.aae119,
    tc93.aae120,
    tc93.aae122,
    tc93.aae214,
    tc93.aae211,
    tc93.aae217,
    tc93.aae236,
    tc93.aae219,
    tc93.aae220,
    tc93.aae222,
    tc93.aae314,
    tc93.aae311,
    tc93.aae317,
    tc93.aae336,
    tc93.aae319,
    tc93.aae320,
    tc93.aae322,
    tc93.atc910,
    tc93.aae011,
    tc93.aae017,
    tc93.aae036,
    tc93.aae019,
    tc93.aae020,
    tc93.aae013,
    tc93.aae002,
    tc93.aae001,
    tc93.atc900,
    COALESCE(ac10.baa000, 0::numeric)::numeric(12,2) AS baa000,
    COALESCE(ac10.baa001, 0::numeric)::numeric(12,2) AS baa001,
    COALESCE(ac10.baa002, 0::numeric)::numeric(12,2) AS baa002,
    COALESCE(ac10.baa003, 0::numeric)::numeric(12,2) AS baa003,
    COALESCE(ac10.bba001, 0::numeric)::numeric(12,2) AS bba001,
    COALESCE(ac10.bba002, 0::numeric)::numeric(12,2) AS bba002,
    COALESCE(ac10.bba003, 0::numeric)::numeric(12,2) AS bba003,
    COALESCE(ac10.bba004, 0::numeric)::numeric(12,2) AS bba004,
    COALESCE(ac10.bba005, 0::numeric)::numeric(12,2) AS bba005,
    COALESCE(ac10.bba000, 0::numeric)::numeric(12,2) AS bba000,
    COALESCE(ac10.caa001, 0::numeric)::numeric(12,2) AS caa001,
    COALESCE(ac10.caa002, 0::numeric)::numeric(12,2) AS caa002,
    COALESCE(ac10.bba200, 0::numeric)::numeric(12,2) AS bba200,
    COALESCE(ac10.baa200, 0::numeric)::numeric(12,2) AS baa200,
    COALESCE(ac10.daa001, 0::numeric)::numeric(12,2) AS daa001,
    COALESCE(ac10.atc93af, 0::numeric)::numeric(12,2) AS atc93af,
    COALESCE(ac10.bba100, 0::numeric)::numeric(12,2) AS bba100,
    COALESCE(ac10.baa100, 0::numeric)::numeric(12,2) AS baa100,
    COALESCE(ac10.caa101, 0::numeric)::numeric(12,2) AS caa101,
    COALESCE(ac10.caa102, 0::numeric)::numeric(12,2) AS caa102,
    COALESCE(ac10.bba300, 0::numeric)::numeric(12,2) AS bba300,
    COALESCE(ac10.baa300, 0::numeric)::numeric(12,2) AS baa300,
    COALESCE(ac10.baa101, 0::numeric)::numeric(12,2) AS baa101,
    COALESCE(ac10.baa102, 0::numeric)::numeric(12,2) AS baa102,
    COALESCE(ac10.baa103, 0::numeric)::numeric(12,2) AS baa103,
    COALESCE(tc93.atc9p2, 0::numeric)::numeric(12,2) AS atc9p2,
    COALESCE(tc93.atc9p3, 0::numeric)::numeric(12,2) AS atc9p3,
    ( SELECT tc90.aae005
           FROM tc90
          WHERE tc90.atc900 = tc93.atc900) AS aae005,
    ( SELECT tc90.aae00b
           FROM tc90
          WHERE tc90.atc900 = tc93.atc900) AS aae00b,
    ( SELECT tb93.atb90y
           FROM tb93
          WHERE tb93.atb930 = tc93.atb930) AS atb90y,
    ( SELECT count(1) AS count
           FROM tc8g
          WHERE tc8g.atc930 = tc93.atc930 AND tc8g.atc8g4::text = '1'::text) AS atc8g0,
    ( SELECT tc90.aae00a
           FROM tc90
          WHERE tc90.atc900 = tc93.atc900) AS aae00a,
    ( SELECT tc90.atc904
           FROM tc90
          WHERE tc90.atc900 = tc93.atc900) AS atc904,
    tc93.atc93ag,
    to_char(COALESCE(( SELECT tc30.atc301
           FROM tc30
          WHERE tc30.aae001 = tc93.aae002 AND tc30.aac002::text = tc93.aac002::text), 0::numeric)) AS atc301,
    to_char(COALESCE(( SELECT tc30.atc302
           FROM tc30
          WHERE tc30.aae001 = tc93.aae002 AND tc30.aac002::text = tc93.aac002::text), 0::numeric)) AS atc302,
    to_char(COALESCE(( SELECT tc30.atc303
           FROM tc30
          WHERE tc30.aae001 = tc93.aae002 AND tc30.aac002::text = tc93.aac002::text), 0::numeric)) AS atc303,
    to_char(COALESCE(( SELECT tc30.atc304
           FROM tc30
          WHERE tc30.aae001 = tc93.aae002 AND tc30.aac002::text = tc93.aac002::text), 0::numeric)) AS atc304,
    to_char(COALESCE(( SELECT tc30.atc305
           FROM tc30
          WHERE tc30.aae001 = tc93.aae002 AND tc30.aac002::text = tc93.aac002::text), 0::numeric)) AS atc305,
    to_char(COALESCE(( SELECT tc30.atc306
           FROM tc30
          WHERE tc30.aae001 = tc93.aae002 AND tc30.aac002::text = tc93.aac002::text), 0::numeric)) AS atc306
   FROM tc93
     LEFT JOIN v_ac10 ac10 ON tc93.atc900 = ac10.atc900 AND tc93.atc937::text = '1'::text AND tc93.aae001 = ac10.aae001 AND tc93.atb930 = ac10.atb930
  WHERE tc93.aae002 > '201612'::numeric
  ORDER BY (( SELECT tc90.atc904
           FROM tc90
          WHERE tc90.atc900 = tc93.atc900)), tc93.atc930;
