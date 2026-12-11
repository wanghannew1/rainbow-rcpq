 SELECT atc9a0,
    aab004,
    aab004_1,
    aac001,
    aac002,
    aac003,
    atc9a8,
    atc9a9,
    aae036,
    ( SELECT max(tc97.atc978::text) AS max
           FROM tc97
          WHERE tc97.aac001 = tc9a.aac001::numeric AND tc97.atc977::text = '1'::text) AS atc978
   FROM tc9a;
