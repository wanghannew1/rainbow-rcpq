--
-- PostgreSQL database dump
--

\restrict 2RE7zGgYj4MXbAK5S8Tbffaz0JveEzJJp1bDIthjp95QFStDloDq9fIo4SsexlD

-- Dumped from database version 16.16 (Ubuntu 16.16-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.16 (Ubuntu 16.16-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: aa75; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.aa75 (
    aaa750 numeric(16,0) NOT NULL,
    baz001 numeric(16,0),
    baz002 numeric(16,0),
    aaa730 numeric(16,0),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12),
    aaa731 character varying(20),
    acc700 numeric(16,0),
    aac002 character varying(18),
    aac003 character varying(20),
    aac004 character varying(3),
    acc740 character varying(20),
    acc704 character varying(3),
    acc70a character varying(3)
);


--
-- Name: aa77; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.aa77 (
    aaa770 numeric(16,0) NOT NULL,
    baz001 numeric(16,0),
    baz002 numeric(16,0),
    aaa771 numeric(6,0),
    aaa772 numeric(6,0),
    aaa773 character varying(3),
    aaa774 numeric(38,2),
    aae013 character varying(100),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12)
);


--
-- Name: aa78; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.aa78 (
    aaa780 numeric(16,0) NOT NULL,
    baz001 numeric(16,0),
    baz002 numeric(16,0),
    aaa781 date,
    aaa782 date,
    aaa783 character varying(3),
    aae013 character varying(100),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12)
);


--
-- Name: ab01_lb; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.ab01_lb (
    aab001 character varying(14) NOT NULL,
    aab004 character varying(100),
    aab019 character varying(3),
    aab003 character varying(15),
    aab020 character varying(3),
    aab002 character varying(20),
    aab036 timestamp without time zone,
    aab021 character varying(3),
    aab022 character varying(6),
    aab013 character varying(20),
    aab014 character varying(18),
    aab015 character varying(20),
    aae006 character varying(80),
    aae007 character varying(6),
    aab006 character varying(3),
    aab007 character varying(50),
    aab008 timestamp without time zone,
    aab009 numeric(3,0),
    aab051 character varying(3),
    aae119 character varying(3),
    aab000 numeric(16,0)
);


--
-- Name: tb8a; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.tb8a (
    atb8a0 numeric(16,0) NOT NULL,
    atb8a1 character varying(20),
    atb8a4 character varying(100),
    atb8a6 character varying(40),
    atb8a7 character varying(100),
    atb8a8 date,
    atb8a9 character varying(3),
    aae013 character varying(100),
    aae011 character varying(20),
    aae017 character varying(20),
    aae036 timestamp without time zone,
    aae019 character varying(32),
    aae020 character varying(100),
    aae022 character varying(12),
    baz001 numeric(16,0),
    baz002 numeric(16,0)
);


--
-- Name: yth_dwcb; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.yth_dwcb (
    aab001 character varying(14) NOT NULL,
    aab004 character varying(100),
    aab003 character varying(15),
    aab002 character varying(20),
    aae141 character varying(3),
    aab050 timestamp without time zone
);


--
-- Name: yth_dwjf; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.yth_dwjf (
    aab001 character varying(14) NOT NULL,
    aab004 character varying(100),
    aab003 character varying(15),
    aab002 character varying(20),
    aae003 character varying(6),
    aae141 character varying(3),
    aab201 numeric(38,2),
    aab191 timestamp without time zone
);


--
-- Name: yth_grcb; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.yth_grcb (
    aac001 character varying(14) NOT NULL,
    aac002 character varying(18),
    aac003 character varying(20),
    aac004 character varying(3),
    aac006 timestamp without time zone,
    aab001 character varying(14),
    aae141 character varying(3),
    aae041 character varying(6),
    aae042 character varying(6)
);


--
-- Name: yth_grjf; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.yth_grjf (
    aac001 character varying(14) NOT NULL,
    aac002 character varying(18),
    aac003 character varying(20),
    aac004 character varying(3),
    aac006 timestamp without time zone,
    aab001 character varying(14),
    aab004 character varying(100),
    aab019 character varying(3),
    aae003 character varying(6),
    aae141 character varying(3),
    aae143 character varying(3),
    aac150 numeric(38,2),
    aac123 numeric(38,2),
    aac130 numeric(38,2),
    aae114 character varying(3),
    aae210 character varying(15)
);


--
-- Name: aa75 pk_aa75; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.aa75
    ADD CONSTRAINT pk_aa75 PRIMARY KEY (aaa750);


--
-- Name: aa77 pk_aa77; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.aa77
    ADD CONSTRAINT pk_aa77 PRIMARY KEY (aaa770);


--
-- Name: aa78 pk_aa78; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.aa78
    ADD CONSTRAINT pk_aa78 PRIMARY KEY (aaa780);


--
-- Name: ab01_lb pk_ab01_lb; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ab01_lb
    ADD CONSTRAINT pk_ab01_lb PRIMARY KEY (aab001);


--
-- Name: tb8a pk_tb8a; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tb8a
    ADD CONSTRAINT pk_tb8a PRIMARY KEY (atb8a0);


--
-- Name: yth_dwcb pk_yth_dwcb; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.yth_dwcb
    ADD CONSTRAINT pk_yth_dwcb PRIMARY KEY (aab001);


--
-- Name: yth_dwjf pk_yth_dwjf; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.yth_dwjf
    ADD CONSTRAINT pk_yth_dwjf PRIMARY KEY (aab001);


--
-- Name: yth_grcb pk_yth_grcb; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.yth_grcb
    ADD CONSTRAINT pk_yth_grcb PRIMARY KEY (aac001);


--
-- Name: yth_grjf pk_yth_grjf; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.yth_grjf
    ADD CONSTRAINT pk_yth_grjf PRIMARY KEY (aac001);


--
-- PostgreSQL database dump complete
--

\unrestrict 2RE7zGgYj4MXbAK5S8Tbffaz0JveEzJJp1bDIthjp95QFStDloDq9fIo4SsexlD

