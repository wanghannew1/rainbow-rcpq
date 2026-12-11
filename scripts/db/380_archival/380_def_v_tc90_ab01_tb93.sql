 SELECT a.atc900,
    a.aae002,
    a.aae003,
    a.aab004,
    c.atb931,
    b.aaa030,
    b.aaa031,
    a.aac003,
    a.aac002,
    a.aac004,
    a.aac008,
    a.aaa001,
    a.atc90p,
    lat1.aae013 AS aae013_1,
    a.aaa201,
    a.aaa202,
    a.aaa203,
    a.aaa204,
    a.aaa208,
    a.aaa209,
    a.aaa100,
    a.aaa101,
    a.aaa005,
    a.atc90pa,
        CASE
            WHEN "substring"(a.aaa110::text, 3, 2) = '99'::text THEN lat2.aae013
            ELSE lat3.aae013
        END AS aae013_2,
    lat4.aaa90y,
    a.aaa601,
    a.aaa602,
    a.aaa603,
    a.aaa604,
    a.aaa608,
    a.aaa609,
    a.aaa110,
    a.aaa111,
    a.aaa009,
    a.atc90pb,
    lat5.aae013 AS aae013_4,
    a.aaa901,
    a.aaa902,
    a.aaa903,
    a.aaa904,
    a.aaa908,
    a.aaa909,
    a.aaa130,
    a.aaa131,
    a.aaa004,
    a.atc90w,
    lat6.abp003 AS aae013_3,
    lat7.aaa90z,
    a.aaa501,
    a.aaa502,
    a.aaa503,
    a.aaa504,
    a.aaa508,
    a.aaa509,
    a.aaa120,
    a.aaa121,
    a.aaa301,
    a.aaa302,
    a.aaa303,
    a.aaa304,
    a.aaa305,
    a.aaa306,
    a.atb90s,
    a.aae036,
    a.aae019,
    a.aae020,
    a.atb90r,
    a.aae005,
    b.bae011 AS zzz011
   FROM tc90 a,
    ab01 b,
    tb93 c
     LEFT JOIN LATERAL ( SELECT tc9w_bp.aae013
           FROM tc9w_bp
          WHERE tc9w_bp.aaa90w::text = '2'::text AND tc9w_bp.aae002 = a.aaa208 AND tc9w_bp.aac003::text = a.aac003::text AND tc9w_bp.aac002::text = a.aac002::text
         LIMIT 1) lat1 ON true
     LEFT JOIN LATERAL ( SELECT tc9w_bp01.aae013
           FROM tc9w_bp01
          WHERE tc9w_bp01.aae002 = a.aaa608 AND tc9w_bp01.aac003::text = a.aac003::text AND tc9w_bp01.aac002::text = a.aac002::text
         LIMIT 1) lat2 ON true
     LEFT JOIN LATERAL ( SELECT tc9w1.aae013
           FROM tc9w1
          WHERE tc9w1.aae002 = "substring"(pkg_common.get_param()::text, 1, 6)::numeric AND tc9w1.aac003::text = a.aac003::text AND tc9w1.aac002::text = a.aac002::text
         LIMIT 1) lat3 ON true
     LEFT JOIN LATERAL ( SELECT tc9w_bp04.aaa90y
           FROM tc9w_bp04
          WHERE tc9w_bp04.aae002 = "substring"(pkg_common.get_param()::text, 1, 6)::numeric AND tc9w_bp04.aac003::text = a.aac003::text AND tc9w_bp04.aac002::text = a.aac002::text
         LIMIT 1) lat4 ON true
     LEFT JOIN LATERAL ( SELECT tc9w_bp09.aae013
           FROM tc9w_bp09
          WHERE tc9w_bp09.aaa90w::text = '2'::text AND tc9w_bp09.aae002 = a.aaa908 AND tc9w_bp09.aac003::text = a.aac003::text AND tc9w_bp09.aac002::text = a.aac002::text
         LIMIT 1) lat5 ON true
     LEFT JOIN LATERAL ( SELECT tc9u_bp03.abp003
           FROM tc9u_bp03
          WHERE tc9u_bp03.ace10a::text = '1'::text AND tc9u_bp03.aae002 = a.aaa208 AND tc9u_bp03.aac003::text = a.aac003::text AND tc9u_bp03.abp002::text = a.aac002::text
         LIMIT 1) lat6 ON true
     LEFT JOIN LATERAL ( SELECT tc9w_bp02.aaa90z
           FROM tc9w_bp02
          WHERE tc9w_bp02.aae002 = a.aaa508 AND tc9w_bp02.aac003::text = a.aac003::text AND tc9w_bp02.aac002::text = a.aac002::text
         LIMIT 1) lat7 ON true
  WHERE a.aab001 = b.aab001 AND a.atb930 = c.atb930;
