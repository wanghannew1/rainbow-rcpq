 SELECT atc900,
    atb930,
    aae001,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(bba001, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba001,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(bba002, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba002,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(bba003, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba003,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(bba004, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba004,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(bba005, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba005,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(bba000, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba000,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(baa001, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa001,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(baa002, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa002,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(baa003, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa003,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(baa000, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa000,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN COALESCE(caa001, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS caa001,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN COALESCE(caa002, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS caa002,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(atb90t, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS atb90t,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(bba000, 0::numeric)
                ELSE 0::numeric
            END +
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN COALESCE(caa001, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba200,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(baa000, 0::numeric)
                ELSE 0::numeric
            END +
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN COALESCE(caa002, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa200,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(daa001, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS daa001,
    sum(
        CASE
            WHEN NOT atc9en::text IS DISTINCT FROM '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN COALESCE(atc93af, 0::numeric)
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS atc93af,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN bba000
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba100,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN baa000
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa100,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN caa001
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS caa101,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN caa002
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS caa102,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN bba000
                ELSE 0::numeric
            END +
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN caa001
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS bba300,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN baa000
                ELSE 0::numeric
            END +
            CASE
                WHEN NOT aac105::text IS DISTINCT FROM '1'::text THEN caa002
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa300,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN baa001
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa101,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN baa002
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa102,
    sum(
        CASE
            WHEN atc9en::text <> '3'::text THEN
            CASE
                WHEN NOT aac104::text IS DISTINCT FROM '1'::text THEN baa003
                ELSE 0::numeric
            END
            ELSE 0::numeric
        END) AS baa103
   FROM ac10
  WHERE aae001 > 201512::numeric AND atc9t4::text = '3'::text
  GROUP BY atc900, atb930, aae001;
