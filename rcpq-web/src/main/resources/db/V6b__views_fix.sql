-- V6b: 视图修复(兼容函数+文本转换+重试)
CREATE OR REPLACE FUNCTION nvl(anycompatible, anycompatible) RETURNS anycompatible
LANGUAGE sql IMMUTABLE AS 'SELECT coalesce($1, $2)';

-- 380勘(补账·前置): 三辅助函数 dev 在役但迁移链从未在 V6b 之前建过——V8:266-268 有同款
-- to_char(numeric)/to_number(text)+fun_缴费基数(text×4), 但文件序在 V6b 之后=V6b 建视图时
-- 不在册(dryrun 实弹三型 does not exist 全中)。此处 OR REPLACE 幂等前置, V8 后置重建无害。
-- fun_缴费基数 numeric 重载=dev 手造委托形(pg_get_functiondef 实文提取), 补账入册。
CREATE OR REPLACE FUNCTION to_char(n numeric) RETURNS text LANGUAGE sql IMMUTABLE AS 'SELECT n::text';
CREATE OR REPLACE FUNCTION to_number(s text) RETURNS numeric LANGUAGE sql IMMUTABLE AS 'SELECT s::numeric';
CREATE OR REPLACE FUNCTION fun_缴费基数(prm_bx text, prm_aae002 text, prm_aaa100 text, prm_js text)
RETURNS text LANGUAGE plpgsql IMMUTABLE AS $fn$
DECLARE
  v_cat text; r_lo numeric := 0; r_hi numeric;
BEGIN
  v_cat := CASE prm_bx
             WHEN '1' THEN '1'
             WHEN '2' THEN CASE WHEN substr(prm_aaa100, 3, 2) = '99' THEN '3' ELSE '5' END
             WHEN '3' THEN CASE WHEN substr(prm_aaa100, 3, 2) = '99' THEN '2' ELSE '4' END
             WHEN '4' THEN CASE WHEN substr(prm_aaa100, 3, 2) = '99' THEN '6' ELSE '7' END
           END;
  IF v_cat IS NULL THEN RETURN prm_js; END IF;
  BEGIN
    SELECT aaa985, aaa986 INTO r_lo, r_hi FROM aa98
    WHERE aaa981 = v_cat AND aaa987 <= prm_aae002::numeric AND aaa988 >= prm_aae002::numeric;
  EXCEPTION WHEN OTHERS THEN
    RETURN prm_js;  -- 无行/多行/非数值: 原 EXCEPTION 路径 = 不夹紧(V8 同款)
  END;
  IF prm_js::numeric < r_lo THEN RETURN r_lo::text; END IF;
  IF prm_js::numeric > r_hi THEN RETURN r_hi::text; END IF;
  RETURN prm_js;
END $fn$;
CREATE OR REPLACE FUNCTION fun_缴费基数(prm_bx text, prm_aae002 text, prm_aaa100 text, prm_js numeric)
RETURNS text LANGUAGE sql IMMUTABLE AS $fn$
  SELECT fun_缴费基数(prm_bx, prm_aae002, prm_aaa100, prm_js::text)
$fn$;

-- 380勘(补账·前置): pkg_common 会话参数桥——dev 手造 schema+双函数(custom GUC rcpq.param_value),
-- 迁移链从未落档; V11 八视图 dev 真身引 pkg_common.get_param()(净链实弹 schema does not exist)。
CREATE SCHEMA IF NOT EXISTS pkg_common;
CREATE OR REPLACE FUNCTION pkg_common.get_param() RETURNS numeric LANGUAGE plpgsql AS $function$
  BEGIN RETURN nullif(current_setting('rcpq.param_value', true), '')::numeric; END;
$function$;
CREATE OR REPLACE FUNCTION pkg_common.set_param(num numeric) RETURNS numeric LANGUAGE plpgsql AS $function$
  BEGIN PERFORM set_config('rcpq.param_value', num::text, false); RETURN num; END;
$function$;

-- 380勘(补账·前置): bae_void 五表列前置——dev 五表在役(ac01/tb90/tb91/tb92/tc40·deploy 补丁册同款
-- varchar(3) NOT NULL DEFAULT '0'), 但补丁册在迁移链之后=V6b 视图(V_TC90_TB90_TB93/V_TC90_TB91
-- 等真身引 bae_void)建时不在册。此处 IF NOT EXISTS 前置, 补丁册后置重放无害。
ALTER TABLE tb90 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
ALTER TABLE tb91 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
ALTER TABLE tb92 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
ALTER TABLE ac01 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';
ALTER TABLE tc40 ADD COLUMN IF NOT EXISTS bae_void varchar(3) NOT NULL DEFAULT '0';

-- 380勘: SYS_CODELIST 视图段摘除——V6:2071 已建同名表(dev 现役=表), 视图同名必炸
-- "is not a view"; 代码面零引用。V6b 其余视图(TAB_SJBG/V_AA12 等)保留。

-- 380勘: TAB_SJBG 视图段摘除——同 V6:2400 同名表冲突+Oracle 字典物依赖(380勘 V6 段注)。

CREATE OR REPLACE VIEW V_AA12 AS
select ID,
       PARENTID,
       HASCHILD,
       LABEL,
       SPELL,
       ISCOMMON,
       ISVALID,
       BAZ001,
       BAZ002,
       ORDNUMBER,
       FLOOR,
       (CASE WHEN ORDNUMBER LIKE '33%' THEN '1'||ORDNUMBER ELSE '2'||ORDNUMBER END) AS PXH
--ALTER VIEW V_AA12 ADD CONSTRAINT PK_V_AA12 PRIMARY KEY (ID) DISABLE NOVALIDATE;
  FROM AA12 aa12;




CREATE OR REPLACE VIEW V_AB01_AA03 AS
SELECT A.AAB001,
       A.AAB004,
       B.AAA030,
       B.AAA031,
       --alter view v_ab01_aa03 add constraint pk_v_ab01_aa03 primary key (aab001) DISABLE NOVALIDATE
       B.AAA032,
       B.AAA033
  FROM AB01 A, AA03 B
 WHERE A.AAA030 = B.AAA030;

CREATE OR REPLACE VIEW V_AB01_AB07 AS
SELECT t.aab001,
       a.aab004,
       a.AAE007,
       a.AAE006,
       t.AAC003,
       t.id
--alter view v_ab01_ab07 add constraint pk_v_ab01_ab07 primary key (ID) DISABLE NOVALIDATE
 from ab01 a, ab07 t
 where a.aab001 = t.aab001
 AND t.AAB078='1';

CREATE OR REPLACE VIEW V_AB01_TB90 AS
SELECT AAB003,
       AAB020,
       AAB998,
       --alter view v_ab01_tb90 add constraint pk_v_ab01_tb90 primary key (ATB900) DISABLE NOVALIDATE
       AAB013,
       AAB014,
       AAB00E,
       t.ATB900,
       t.AAB001,
       t.AAB004,
       t.ATB903,
       t.ATB904,
       t.ATB905,
       t.ATB906,
       t.ATB907,
       t.ATB908,
       t.ATB909,
       t.ATB90A,
       t.ATB90B,
       t.ATB90C,
       t.AAE100,
       t.AAE013,
       t.ATB90D,
       t.ATB90E,
       t.ATB90F,
       t.ATB90G,
       t.ATB90H,
       t.ATB90I,
       t.ATB90J,
       t.AAB301,
       t.AAA021,
       t.ATB90K,
       t.ATB90L,
       t.ATB90M,
       t.ATB90N,
       t.ATB90O,
       t.ATB90P,
       t.AAE011,
       t.AAE017,
       t.AAE036,
       t.AAE019,
       t.AAE020,
       t.AAE022,
       t.ATB90R,
       t.ATB90S,
       t.ATB90T,
       t.ATB90U,
       t.ATB90V,
       t.BAE011,
       t.BAE017,
       t.BAE036,
       t.BAE019,
       t.BAE020,
       t.BAE022,
       t.ATB910,
       t.ATB90W,
       t.ATB90Y,
       t.ATB90Q,
       t.ATB90Z,
       t.AAB00A,
       t.ATB90AA,
       t.ATB90AB,
       t.ATB90AC,
       t.ATB90AD,
       t.AAB311,
       t.AAA121,
       t.AAB321,
       t.AAA221,
       a.bae011 aaz011
  FROM AB01 A, TB90 T
 WHERE A.AAB001 = T.AAB001;

-- 380勘(补账): 原段无逻辑删过滤——dev 服役真身多 AND tb90.bae_void='0'(337 批列改造配套
-- 手修, 迁移链从未落档; 80 视图对拍门逮住), 换 dev pg_get_viewdef 真身。
CREATE OR REPLACE VIEW V_AB01_TB90_TB93 AS
 SELECT ab01.aab001,
    ab01.aab003,
    ab01.aab004,
    ab01.aab00a,
    ab01.aab998,
    ab01.aab020,
    ab01.aab013,
    ab01.aab014,
    ab01.aab00e,
    ab01.id,
    ab01.parentid,
    ab01.aaa030,
    ab01.aaa031,
    tb90.atb900,
    tb90.atb903,
    tb90.atb904,
    tb90.atb905,
    tb90.atb906,
    tb90.atb907,
    tb90.aae100,
    tb93.atb90d,
    tb93.atb90e,
    tb93.atb90f,
    tb93.atb90g,
    tb93.atb90h,
    tb93.atb90i,
    tb93.atb90j,
    tb93.aab301,
    tb93.aaa021,
    tb93.aab311,
    tb93.aaa121,
    tb93.aab321,
    tb93.aaa221,
    tb90.atb90k,
    tb90.atb90l,
    tb90.atb90m,
    tb90.atb90n,
    tb90.atb90o,
    tb90.atb90p,
    tb90.atb90r,
    tb93.atb90s,
    tb90.atb90t,
    tb93.atb930,
    tb93.atb931,
    tb93.bbb002,
    tb93.atb932,
    tb93.atb933,
    tb93.atb934,
    tb93.atb935,
    tb93.atb936,
    tb93.atb937,
    tb93.atb938,
    tb93.aae006,
    tb93.atb90ac,
    tb93.atb939,
    tb93.atb90y,
    tb93.atb90aa,
    tb93.atb90ab,
    tb93.atb90c,
    tb93.atb90a,
    tb93.atb90b,
    tb93.atb90z,
    tb93.atb90ad,
    tb93.atb90ae,
    tb93.atb93t,
    tb93.atb93u,
    tb93.atb90af,
    ab01.bae011 AS zzz011,
    ( SELECT sys_org_user_unit.aae019
           FROM sys_org_user_unit
          WHERE sys_org_user_unit.aae011 = ab01.bae011::text) AS zzz019,
    ( SELECT count(1) AS count
           FROM tc90
          WHERE tc90.atb930 = tb93.atb930) AS rs
   FROM ab01,
    tb90,
    tb93
  WHERE ab01.aab001 = tb90.aab001 AND tb93.atb900 = tb90.atb900 AND tb90.bae_void::text = '0'::text;
;

CREATE OR REPLACE VIEW V_AB01_TB93 AS
SELECT A.AAA030, A.AAA031, A.BAE011, B.BAZ001,B.BAZ002,B.ATB930,B.ATB900,B.AAB001,B.ATB931,B.BBB002,B.ATB932,B.ATB933,B.ATB934,B.ATB935,B.AAB998,B.ATB936,B.ATB937,B.ATB938,B.AAE006,B.ATB90AC,B.ATB939,B.ATB90Y,B.ATB90AA,B.ATB90AB,B.ATB90C,B.ATB90A,B.ATB90B,B.ATB90Z,B.ATB90AD,B.AAE013,B.AAE011,B.AAE017,B.AAE036,B.AAE019,B.AAE020,B.AAE022,B.ATB900_1,B.ATB90AE,B.ATB90AF,B.ATB90D,B.ATB90E,B.ATB90F,B.ATB90G,B.ATB90H,B.ATB90I,B.ATB90J,B.AAB301,B.AAA021,B.AAB311,B.AAA121,B.AAB321,B.AAA221,B.ATB90S,B.AAA803,B.ATB93T,B.ATB93U
--alter view v_ab01_tb93 add constraint pk_v_ab01_tb93 primary key (ATB930) DISABLE NOVALIDATE
  FROM AB01 A, TB93 B
 WHERE A.AAB001 = B.AAB001;

CREATE OR REPLACE VIEW V_AB01_TB96 AS
SELECT A.BAE011 AAZ011,
       B.BAZ001,
       B.BAZ002,
       B.ATB960,
       B.ATB930,
       B.ATB931,
       B.AAB001,
       B.AAB004,
       B.AAA030,
       B.AAA031,
       B.ATC937,
       B.AAE002,
       B.ATB961,
       B.ATB962,
       B.ATB96Z,
       B.AAE013,
       B.AAE011,
       B.AAE017,
       B.AAE036,
       B.AAE019,
       B.AAE020,
       --alter view V_AB01_TB96 add constraint pk_V_AB01_TB96 primary key (ATB960) DISABLE NOVALIDATE
       B.AAE022
  FROM AB01 A, TB96 B
 WHERE A.AAB001 = B.AAB001;

CREATE OR REPLACE VIEW V_AB01_TREE AS
select aab001,
       ID,
       PARENTID,
       HASCHILD,
       aab004 LABEL,
       aab004 SPELL,
       isvalid ISCOMMON,
       isvalid ISVALID,
       BAZ001,
       BAZ002,
       ordernum
--ALTER VIEW v_AB01_TREE ADD CONSTRAINT PK_V_AB01_TREE PRIMARY KEY (AAB001) DISABLE NOVALIDATE;
  FROM AB01;

CREATE OR REPLACE VIEW V_AC01_TC97 AS
select     a.aac002,
       a.aac003,
       t.BAZ001,
       t.BAZ002,
       t.ATC970,
       t.ID,
       --alter view v_ac01_tc97 add constraint pk_v_ac01_tc97 primary key (ATC970) DISABLE NOVALIDATE
       t.AAC001,
       t.ATC971,
       t.ATC972,
       t.ATC975,
       t.ATC976,
       t.ATC97C,
       t.ATC977,
       t.AAE011,
       t.AAE017,
       t.AAE036,
       t.AAE019,
       t.AAE020,
       t.AAE022,
       t.BAE011,
       t.BAE017,
       t.BAE036,
       t.BAE019,
       t.BAE020,
       t.BAE022,
       t.AAE013,
       t.AAA001,
       t.AAA004,
       t.ATC978,
       t.ATC979,
       t.ATC97B,
       t.AAE113,
       t.ATC97A,
       t.AAE111,
       t.AAE117,
       t.AAE136,
       t.AAE119,
       t.AAE120,
       t.AAE122,
       t.ATC97D,
       t.ATC97E,
       t.ATC97F
      from ac01 a, tc97 t
      where a.aac001 = t.aac001;


CREATE OR REPLACE VIEW V_AC10_LIST AS
SELECT ATC900,
       AAE001,
       AAA301,
       AAA303,
       SUM(NVL(BBA000, 0)) BBA000,
       SUM(NVL(BBA001, 0)) BBA001,
       SUM(NVL(BBA002, 0)) BBA002,
       SUM(NVL(BBA003, 0)) BBA003,
       SUM(NVL(BBA004, 0)) BBA004,
       SUM(NVL(BBA005, 0)) BBA005,
       SUM(NVL(BAA000, 0)) BAA000,
       SUM(NVL(BAA001, 0)) BAA001,
       SUM(NVL(BAA002, 0)) BAA002,
       SUM(NVL(BAA003, 0)) BAA003,
       SUM(NVL(CAA001, 0)) CAA001,
       SUM(NVL(CAA002, 0)) CAA002,
       SUM(NVL(BBA200, 0)) BBA200,
       SUM(NVL(BAA200, 0)) BAA200,
       SUM(NVL(ATC9EH, 0)) ATC9EH
   --ALTER VIEW v_ac10_list ADD CONSTRAINT PK_v_ac10_list PRIMARY KEY (ATC900,AAE001) DISABLE NOVALIDATE;
  FROM AC10
 WHERE AAC104 = '1'
   --AND AAC105 = '1'
   AND AAC102 = '1'
 GROUP BY ATC900, AAE001,AAA301,AAA303;

CREATE OR REPLACE VIEW V_AC10_LIST2 AS
SELECT ATC900,
       AAE001,
       AAA301,
       AAA303,
       SUM(NVL(BBA000, 0)) BBA000,
       SUM(NVL(BBA001, 0)) BBA001,
       SUM(NVL(BBA002, 0)) BBA002,
       SUM(NVL(BBA003, 0)) BBA003,
       SUM(NVL(BBA004, 0)) BBA004,
       SUM(NVL(BBA005, 0)) BBA005,
       SUM(NVL(BAA000, 0)) BAA000,
       SUM(NVL(BAA001, 0)) BAA001,
       SUM(NVL(BAA002, 0)) BAA002,
       SUM(NVL(BAA003, 0)) BAA003,
       SUM(NVL(CAA001, 0)) CAA001,
       SUM(NVL(CAA002, 0)) CAA002,
       SUM(NVL(BBA200, 0)) BBA200,
       SUM(NVL(BAA200, 0)) BAA200,
       SUM(NVL(ATC9EH, 0)) ATC9EH
   --ALTER VIEW v_ac10_list ADD CONSTRAINT PK_v_ac10_list2 PRIMARY KEY (ATC900,AAE001) DISABLE NOVALIDATE;
  FROM AC10
 WHERE AAC105 = '1'
   AND AAC102 = '1'
 GROUP BY ATC900, AAE001,AAA301,AAA303;

CREATE OR REPLACE VIEW V_AC10_MX AS
SELECT AC10.ID, --流水号
       AC10.AAC001, --个人编号
       AC10.ATC900, --员工编号
       AC10.AAB001, --单位编号
       AC10.ATB930, --结算单元编号
       AC10.ATC930, --结算流水号
       AC10.AAE001, --结算年月
       AC10.ATC932, --社保所属年月
       AC10.AAE002, --费用清单年月
       AC10.AAA301, --养老缴费基数
       AC10.AAA302, --医保缴费基数
       AC10.AAA303, --公积金缴费基数
       AC10.AAA304, --失业缴费基数
       AC10.AAA305, --工伤缴费基数
       AC10.AAA306, --生育缴费基数
       AC10.ATB90K, --单位养老保险比例（%）
       AC10.ATB90L, --单位医疗保险比例（%）
       AC10.ATB90M, --单位失业保险比例（%）
       AC10.ATB90N, --单位工伤保险比例（%）
       AC10.ATB90O, --单位生育保险比例（%）
       AC10.ATB90P, --个人养老保险比例（%）
       AC10.ATB90Q, --个人医疗保险比例（%）
       AC10.ATB90R, --个人失业保险比例（%）
       AC10.ATB90S_DW ATC9U2, --单位缴存比例%
       AC10.ATB90S_GR ATC9V9, --个人缴存比例%
       AC10.BBA000, --单位缴纳社保费合计
       AC10.BBA001, --养老单位缴
       AC10.BBA002, --医疗单位缴
       AC10.BBA003, --失业单位缴
       AC10.BBA004, --工伤单位缴
       AC10.BBA005, --生育单位缴
       AC10.BAA000, --个人缴纳社保费合计
       AC10.BAA001, --养老个人缴
       AC10.BAA002, --医疗个人缴
       AC10.BAA003, --失业个人缴
       AC10.CAA001, --单位公积金月缴存额
       AC10.CAA002, --个人公积金月缴存额
       AC10.BBA200, --单位险金合计
       AC10.BAA200, --个人险金合计
       AC10.DAA001, --个人大病
       AC10.ATC93AF, --困难补助
       AC10.AAC101, --补退类型
       AC10.AAC102, --类型
       AC10.AAC103, --数据状态
       AC10.AAC104, --社保处理状态(1成功;2失败)
       AC10.AAC105, --公积金处理状态(1成功;2失败)
       AC10.AAC106, --单位其他费用
       AC10.AAC107, --个人其他费用
       AC10.ATB90A, --管理费
       AC10.ATC9E0, --TC9E主键
       AC10.ATC9EN, --补/退类别
       AC10.AAE013, --备注
       AC10.AAE011, --经办人代码
       AC10.AAE017, --经办机构代码
       AC10.AAE036, --经办日期
       AC10.AAE019, --经办人
       AC10.AAE020, -- 经办机构
       AC10.AAE022, --机构行政区划
       AC10.ATC9EH, --合计（险金）
       AC10.ATC9T0, --TC9T主键
       AC10.AAC108, --异常原因
       AC10.ATC9EO, --是否员工新增时录入(1是0否)
       AC10.ATC9T4, --审核状态
       AC10.AAC109, --数据来源
       AC10.BAZ001,
       TC90.AAC002,
       TC90.AAC003
--alter view V_AC10_MX add constraint pk_V_AC10_MX primary key( id) disable novalidate;
  FROM AC10, TC90
 WHERE AC10.ATC900 = TC90.ATC900;

CREATE OR REPLACE VIEW V_AC10_TC90 AS
SELECT AC10.ID, --流水号
       AC10.AAC001, --个人编号
       AC10.ATC900, --员工编号
       AC10.AAB001, --单位编号
       AC10.ATB930, --结算单元编号
       AC10.ATC930, --结算流水号
       AC10.AAE001, --结算年月
       AC10.ATC932, --社保所属年月
       AC10.AAE002, --费用清单年月
       AC10.AAA301, --养老缴费基数
       AC10.AAA302, --医保缴费基数
       AC10.AAA303, --公积金缴费基数
       AC10.AAA304, --失业缴费基数
       AC10.AAA305, --工伤缴费基数
       AC10.AAA306, --生育缴费基数
       AC10.ATB90K, --单位养老保险比例（%）
       AC10.ATB90L, --单位医疗保险比例（%）
       AC10.ATB90M, --单位失业保险比例（%）
       AC10.ATB90N, --单位工伤保险比例（%）
       AC10.ATB90O, --单位生育保险比例（%）
       AC10.ATB90P, --个人养老保险比例（%）
       AC10.ATB90Q, --个人医疗保险比例（%）
       AC10.ATB90R, --个人失业保险比例（%）
       AC10.ATB90S_DW, --单位缴存比例%
       AC10.ATB90S_GR, --个人缴存比例%
       AC10.AAA308, --个人承担医保缴费基数
       AC10.AAA399, --公务员医疗比例（%）
       AC10.ATB90T, --公务员医疗补助单位缴
       AC10.AAC110, --医保处理状态(1成功;2失败)
       AC10.BBA000, --单位缴纳社保费合计
       AC10.BBA001, --养老单位缴
       AC10.BBA002, --医疗单位缴
       AC10.BBA003, --失业单位缴
       AC10.BBA004, --工伤单位缴
       AC10.BBA005, --生育单位缴
       AC10.BAA000, --个人缴纳社保费合计
       AC10.BAA001, --养老个人缴
       AC10.BAA002, --医疗个人缴
       AC10.BAA003, --失业个人缴
       AC10.CAA001, --单位公积金月缴存额
       AC10.CAA002, --个人公积金月缴存额
       AC10.BBA200, --单位险金合计
       AC10.BAA200, --个人险金合计
       AC10.DAA001, --个人大病
       AC10.DAA002, --个人大病
       AC10.ATC93AF, --困难补助
       AC10.AAC101, --补退类型
       AC10.AAC102, --类型
       AC10.AAC103, --数据状态
       AC10.AAC104, --社保处理状态(1成功;2失败)
       AC10.AAC105, --公积金处理状态(1成功;2失败)
       AC10.AAC106, --单位其他费用
       AC10.AAC107, --个人其他费用
       AC10.ATB90A, --管理费
       AC10.ATC9E0, --TC9E主键
       AC10.ATC9EN, --补/退类别
       AC10.AAE013, --备注
       AC10.AAE011, --经办人代码
       AC10.AAE017, --经办机构代码
       AC10.AAE036, --经办日期
       AC10.AAE019, --经办人
       AC10.AAE020, -- 经办机构
       AC10.AAE022, --机构行政区划
       AC10.ATC9EH, --合计（险金）
       AC10.ATC9T0, --TC9T主键
       AC10.AAC108, --异常原因
       AC10.ATC9EO, --是否员工新增时录入(1是0否)
       AC10.ATC9T4, --审核状态
       AC10.AAC109, --数据来源
       AC10.BAZ001,
       TC90.AAC002,
       TC90.AAC003,
       TB93.ATB931,
       (SELECT AAA030 FROM AB01 WHERE AAB001 = TC90.AAB001) AS AAA030,
       TC90.ATC9V1
--alter view v_ac10_TC90 add constraint pk_v_ac10_TC90 primary key( id) disable novalidate;
  FROM AC10, TC90, TB93
 WHERE AC10.ATC900 = TC90.ATC900
   AND AC10.ATB930 = TB93.ATB930;


CREATE OR REPLACE VIEW V_CBJ AS
SELECT V_AB01_TB90_TB93.ATB930,
       V_AB01_TB90_TB93.ATB931,
       TB93_CBJ.AAE001,
       NVL(TB93_CBJ.ATB90Z_1, 0) ATB90Z_1,
       NVL(TB93_CBJ.ATB90Z_2, 0) ATB90Z_2
    --alter view V_CBJ add constraint pk_V_CBJ primary key( ATB930,AAE001) disable novalidate;
  FROM V_AB01_TB90_TB93
  LEFT JOIN TB93_CBJ
    ON V_AB01_TB90_TB93.ATB930 = TB93_CBJ.ATB930
 ORDER BY V_AB01_TB90_TB93.AAB001, V_AB01_TB90_TB93.ATB930;

CREATE OR REPLACE VIEW V_CC78_TC9J AS
select b.ATC9J0,
       b.AAC001,
       b.AAC002,
       b.AAC003,
       b.AAC004,
       b.AAC005,
       b.AAC006,
       b.AAC007,
       b.AAC011,
       b.AAC017,
       b.AAC024,
       b.AAC181,
       b.AAC180,
       b.AAC182,
       b.AAE005,
       b.AAE006,
       b.AAE007,
       b.AAE036,
       b.ACC782,
       b.ACC783,
       b.AAB004,
       b.ACC7JE,
       b.ATC971,
       b.ATC972,
       b.AAA001,
       b.AAA004,
       b.ATC978,
       b.ATC979,
       --alter view v_cc78_tc9j add constraint pk_v_cc78_tc9j primary key (acc780) DISABLE NOVALIDATE
       b.BAE019,
       b.BAE036,
       b.AAE011,
       b.AAE017,
       b.AAE019,
       b.AAE020,
       b.AAE022,
       a.aae036 as dyaae036,
       a.aae019 as dyaae019,
       a.aae020 as dyaae020,
       a.aae011 as dyaae011,
       a.acc781,
       a.acc780,
       a.AAA731,
       b.aae001,
       b.aae001e,
       b.money
  from cc78 a, tc9j b
 where a.atc9j0 = b.atc9j0;

CREATE OR REPLACE VIEW V_DW_EXPIRE AS
SELECT A.AAB001,A.AAB004, A.AAB00A, A.ATB904, NVL((SELECT AAE007 FROM AB01 WHERE AAB004=B.ATB931),AB.AAE007) AAE007, NVL((SELECT AAE006 FROM AB01 WHERE AAB004=B.ATB931),AB.AAE006) AAE006, B.ATB930,B.ATB931,B.AAE002,B.ATB900,B.RS,AB.AAB00E
  FROM TB90 A,
       AB01 AB,
       (SELECT T.ATB930,
               T.ATB931,
               T.AAE002,
               T.ATB900,
               --alter view v_dw_expire add constraint pk_v_dw_expire primary key (ATB930,AAE002) DISABLE NOVALIDATE
               COUNT(1) RS
          FROM TC8Q T
         GROUP BY T.ATB930, T.ATB931, T.AAE002, T.ATB900) B
 WHERE A.ATB900 = B.ATB900
   AND A.AAB001 = AB.AAB001;

CREATE OR REPLACE VIEW V_DW_EXPIRE_TX AS
SELECT A.AAB001,A.AAB004, A.AAB00A, A.ATB904,(SELECT AAE007 FROM AB01 WHERE AAB001=B.AAB001) AAE007, (SELECT AAE006 FROM AB01 WHERE AAB001=B.AAB001) AAE006, B.ATB930,B.ATB931,B.AAE002,B.ATB900,B.RS,AB.AAB00E,
(SELECT AAB004 FROM AB01 WHERE AAB001=B.AAB001) AAB004_1,(SELECT AAB001 FROM AB01 WHERE AAB001=B.AAB001) AAB001_1
  FROM TB90 A,
       AB01 AB,
       (SELECT T.ATB930,
               T.ATB931,
               T.AAE002,
               T.ATB900,
               T.AAB001,
               --alter view V_DW_EXPIRE_TX add constraint pk_V_DW_EXPIRE_TX primary key (AAB001_1,AAE002) DISABLE NOVALIDATE
               COUNT(1) RS
          FROM TC8Q T
         GROUP BY T.ATB930, T.ATB931, T.AAE002, T.ATB900,T.AAB001) B
 WHERE A.ATB900 = B.ATB900
   AND A.AAB001 = AB.AAB001;

CREATE OR REPLACE VIEW V_DW_TB90 AS
select
       AAB003,
       AAB007,
       AAB010,
       --alter view v_dw_tb90 add constraint pk_v_dw_tb90 primary key (ATB900) DISABLE NOVALIDATE
       AAB011,
       AAB019,
       AAB020,
       AAB048,
       AAB054,
       AAB022,
       AAB021,
       AAB025,
       AAB026,
       AAB052,
       AAB053,
       AAE006,
       AAE007,
       AAB013,
       AAB014,
       AAB023,
       AAE004,
       AAE005,
       AAE015,
       AAE016,
       AAB01D,
       BAB002,
       AAB998,
       AAB00B,
       AAB00C,
       AAB049,
       AAB00E,
        a.bae011 aaz011,
       t.BAZ001,t.BAZ002,t.ATB900,t.AAB001,t.AAB004,t.ATB903,t.ATB904,t.ATB905,t.ATB906,t.ATB907,t.ATB908,t.ATB909,t.ATB90A,t.ATB90B,t.ATB90C,t.AAE100,t.AAE013,t.ATB90D,t.ATB90E,t.ATB90F,t.ATB90G,t.ATB90H,t.ATB90I,t.ATB90J,t.AAB301,t.AAA021,t.ATB90K,t.ATB90L,t.ATB90M,t.ATB90N,t.ATB90O,t.ATB90P,t.AAE011,t.AAE017,t.AAE036,t.AAE019,t.AAE020,t.AAE022,t.ATB90R,t.ATB90S,t.ATB90T,t.ATB90U,t.ATB90V,t.BAE011,t.BAE017,t.BAE036,t.BAE019,t.BAE020,t.BAE022,t.ATB910,t.ATB90W,t.ATB90Y,t.ATB90Q,t.ATB90Z,t.AAB00A,t.ATB90AA,t.ATB90AB,t.ATB90AC,t.ATB90AD
   --alter view V_DW_TB90 add constraint pk_V_DW_TB90 primary key (ATB900) DISABLE NOVALIDATE
  from ab01 a, tb90 t
 where a.aab001 = t.aab001;

CREATE OR REPLACE VIEW V_INVOICE_TC93 AS
SELECT t.aab001,JS.ATB930,
       JS.ATC937,
       JS.AAE002,
       JS.ATC933,
       T.ATB931,
       T.ATB934,
       T.ATB935,
       (SELECT aab004 FROM ab01 WHERE aab001 = t.aab001) aab004,
       (SELECT aab00e FROM ab01 WHERE aab001 = t.aab001) aab00e
  --alter view V_INVOICE_TC93 add constraint pk_V_INVOICE_TC93 primary key( ATB930,ATC937,AAE002) disable novalidate;
  FROM TB93 T,
       (SELECT ATB930, ATC937, AAE002, SUM(ATJ029) ATC933
          FROM TJ02
         WHERE ISLOCK = '1'
         GROUP BY ATB930, ATC937, AAE002) JS
 WHERE JS.ATB930 = T.ATB930;

CREATE OR REPLACE VIEW V_LAST_HT AS
SELECT t.BAZ001,
       t.BAZ002,
       t.ATC900,
       t.ATB930,
       t.ATB900,
       t.AAB001,
       --alter view V_LAST_HT  add constraint pk_V_LAST_HT primary key (ATC900) DISABLE NOVALIDATE
       t.ID,
       t.AAB004,
       t.AAB001_1,
       t.ID_1,
       t.AAB004_1,
       t.AAC001,
       t.AAC003,
       t.AAC002,
       t.AAC004,
       t.AAC006,
       t.ATC901,
       t.AAB299,
       t.BAB305,
       t.AAC017,
       t.AAC011,
       t.AAC024,
       t.AAE006,
       t.AAC009,
       t.AAC005,
       t.AAC033,
       t.AAE005,
       t.AAC181,
       t.AAC180,
       t.AAC182,
       t.AAC183,
       t.AAC007,
       t.AAC015,
       t.AAC184,
       t.ACA111,
       t.ACA112,
       t.AAC014,
       t.BAC014,
       t.AAC185,
       t.AAC025,
       t.AAE008,
       t.AAE00D,
       t.ATC902,
       t.ATC90R,
       t.AAE009,
       t.AAE00A,
       t.AAC013,
       t.AAE00P,
       t.ATC903,
       t.ATC904,
       t.ATC905,
       t.ATC907,
       t.ATC908,
       t.ATC909,
       t.ATC90A,
       t.ATC90B,
       t.ATC90C,
       t.ATC90D,
       t.ATC90E,
       t.ATB904,
       t.ATC90F,
       t.ATC90G,
       t.ATC90H,
       t.AAA001,
       t.AAA002,
       t.AAA003,
       t.AAA004,
       t.AAA100,
       t.AAA101,
       t.AAA201,
       t.AAA202,
       t.AAA301,
       t.AAA302,
       t.AAA303,
       t.AAA304,
       t.AAA305,
       t.AAA306,
       t.ATB90S,
       t.AAA401,
       t.AAA402,
       t.AAA403,
       t.AAA404,
       t.AAA405,
       t.AAA406,
       t.AAA407,
       t.BBB001,
       t.BBB002,
       t.AAE100,
       t.AAE011,
       t.AAE017,
       t.AAE036,
       t.AAE019,
       t.AAE020,
       t.AAE022,
       t.ATC90I,
       t.ATC90J,
       t.ATC90K,
       t.ATC90L,
       t.ATC90M,
       t.ATC90N,
       t.ATC90O,
       t.AAE013,
       t.BAE011,
       t.BAE017,
       t.BAE036,
       t.BAE019,
       t.BAE020,
       t.BAE022,
       t.CCC001,
       t.ATC90X,
       t.ATB903,
       t.ATC90P,
       t.ATC90Q,
       t.ATC90T1,
       t.ATC90T2,
       t.ATC90T3,
       t.ATC90T4,
       t.ATC90T5,
       t.ATC90T6,
       t.ATC90U,
       t.ATB910,
       t.ATB90R,
       t.AAA501,
       t.AAA502,
       t.ATC90W,
       t.ATC9V1,
       t.ATB90AB,
       t.ATC90AA,
       t.ATC90AB,
       t.ATC90AC,
       t.ATC90AD,
       t.ATC90AE,
       t.ATC90AF,
       t.ATC90AG,
       t.ATC90AH,
       t.ATC90AI,
       t.ATC90AJ,
       t.ATC90AK,
       t.ATC90AL,
       t.ATC90AM,
       t.ATC90AN,
       t.ATC90AO,
       t.ATC90AP,
       t.ATC90AQ,
       t.ATC90AR,
       t.ATB90AD,
       t.ATC90AS,
       t.ATC90AT,
       t.ATC90AU,
       t.ATC90AV,
       t.AAE00B,
       t.ATC9WC,
       t.ATC90AW,
       t.AAE002,
       t.AAE003
  FROM TC90 T
 WHERE ATC900 IN (SELECT MAX(ATC900) FROM TC90 A GROUP BY AAC001);




CREATE OR REPLACE VIEW V_TB93_TC9T AS
SELECT A.ATC9T0,--主键
A.ATC900  ,--  员工外键
A.AAC001 ,--   个人编号
A.AAC003 ,--   姓名
A.AAC002 ,--   公民身份号码
A.ATB90X ,--    单位编号
A.AAB004  ,--   派遣单位名称
A.ATB900  ,--   派遣协议流水号
A.AAB001  ,-- 单位编号
A.ATC9T1  ,--   补退标识
A.AAA301 ,--    养老缴费基数
A.AAA302 ,--    医保缴费基数
A.AAA303 ,--     公积金缴费基数
A.AAA304  ,--    失业缴费基数
A.AAA305 ,-- 工伤缴费基数
A.AAA306 ,--     生育缴费基数
A.ATB90K ,--   单位养老保险比例(%)
A.ATB90L ,--  单位医疗保险比例(%)
A.ATB90M ,--  单位失业保险比例(%)
A.ATB90N ,--   单位工伤保险比例(%)
A.ATB90O ,--    单位生育保险比例(%)
A.ATB90P  ,--  个人养老保险比例(%)
A.ATB90Q ,--  个人医疗保险比例(%)
A.ATB90R ,--  个人失业保险比例(%)
A.ATC9U2 ,-- 单位缴存比例(%)
A.ATC9V9 ,-- 个人缴存比例(%)
A.CAA001 ,--单位公积金
A.CAA002 ,--  个人公积金
A.BBA001 ,--  养老单位(元)
A.BBA002  ,--  医疗单位(元)
A.BBA003 ,--   失业单位(元)
A.BBA004  ,-- 工伤单位(元)
A.BBA005  ,-- 生育单位(元)
A.BBA000  ,--  单位社保合计(元)
A.BAA001,--  养老个人(元)
A.BAA002 ,--  医疗个人(元)
A.BAA003,-- 失业个人(元)
A.BAA000  ,-- 个人社保合计(元)
A.ATC9T5 ,-- 个人大病补退(元)
A.ATC93AF  ,-- 困难补助补退
A.ATC9EH ,--  合计
A.ATC932 ,-- 社保所属年月
A.JSNY  ,--  费用结算年月
A.ATC9VC,--公积金补缴回盘状态
A.ATC9EM,-- 社保补缴回盘状态
A.ATC9EN,--补/退类别
A.ATC9TE,--补缴类型
A.AAE013,--备注
A.AAE011,--经办人代码
A.AAE017,--经办机构代码
A.AAE036,-- 经办日期
A.AAE019,--  经办人
A.AAE020,--经办机构
A.AAE022 ,--机构行政区划
A.ATC9E0 ,--申请表主键
A.ATC9T4,--审核状态
A.AAE211,--确认人代码
A.AAE217 ,--确认机构代码
A.AAE236,-- 确认日期
A.AAE219,--确认人
A.AAE220,--确认机构
A.AAE222,-- 确认机构行政区划
A.ATB930 ,--结算单元流水号
A.Atc9tf,--险金审核状态
NVL(a.BBA000,0)+NVL(a.caa001,0) dw_sum,
NVL(a.BAA000,0)+NVL(a.caa002,0) gr_sum,
B.atb931--结算单元名称
       --alter view V_TB93_TC9T add constraint pk_V_TB93_TC9T primary key (ATC9T0) DISABLE NOVALIDATE

  FROM TC9T A, TB93 B
 WHERE A.ATB930 = B.ATB930;


CREATE OR REPLACE VIEW V_TB97_GR AS
SELECT B.BAZ001,
       B.BAZ002,
       B.ATB970,
       B.ATB970_1,
       B.ATB930,
       B.ATB931,
       B.AAB001,
       B.AAB004,
       B.AAA030,
       B.AAA031,
       B.AAC001,
       B.ATC900,
       B.AAC003,
       B.AAC002,
       B.ATB971,
       B.ATB972,
       B.ATB973_1,
       B.ATB973,
       B.ATB974,
       B.ATB975,
       B.ATB976,
       B.DSTATUS,
       B.AAE114,
       B.AAE111,
       B.AAE117,
       B.AAE136,
       B.AAE119,
       B.AAE120,
       B.AAE122,
       B.AAE013,
       B.AAE011,
       B.AAE017,
       B.AAE036,
       B.AAE019,
       B.AAE020,
       B.AAE022,
       B.ATB97Y,
       B.ATB97Z,
       a.bae011 zzz011
       --alter view v_tb97_gr add constraint pk_v_tb97_gr primary key(atb970) disable novalidate;
  FROM ab01 a,TB97 b
 WHERE a.aab001=b.aab001 AND ATB976 = '2';

CREATE OR REPLACE VIEW V_TB98 AS
SELECT B.TKEY,
       A.ATB930,
       A.ATB931,
       A.AAB001,
       A.AAB004,
       A.AAA030,
       A.AAA031,
       A.ATC937,
       A.AAE002,
       A.ATB961,
       A.ATB962,
       A.ATB963,
       A.ATB964,
       A.ATB965,
       A.ATB96Z,
       A.AAE013,
       A.AAE036 TB96_AAE036,
       A.AAE019 TB96_AAE019,
       A.AAE020 TB96_AAE020,
       B.ATB980,
       B.ATB981,
       B.ATB982,
       B.DSTATUS,
       B.AAE013   TB98_AAE013,
       b.AAE036 TB98_AAE036,
       b.AAE019 TB98_AAE019,
       b.AAE020 TB98_AAE020,
       C.BAE011   ZZZ011,
       B.AAE114,
       B.AAE119,
       B.AAE136,
       B.AAE120

--alter view V_TB98 add constraint pk_V_TB98 primary key(ATB980) disable novalidate;
  FROM TB96 A, TB98 B, AB01 C
 WHERE B.ATB982 IN ('10', '20')
   AND A.ATB960 = B.TKEY
   AND A.AAB001 = C.AAB001
UNION
SELECT A.TKEY,
       c.ATB930,
       c.ATB931,
       b.AAB001,
       b.AAB004,
       b.AAA030,
       b.AAA031,
       '1' ATC937,
       A.AAE002,
       0 ATB961,
       0 ATB962,
       0 ATB963,
       0 ATB964,
       0 ATB965,
       '1' ATB96Z,
       A.AAE013,
       A.AAE036 TB96_AAE036,
       A.AAE019 TB96_AAE019,
       A.AAE020 TB96_AAE020,
       A.ATB980,
       A.ATB981,
       A.ATB982,
       A.DSTATUS,
       A.AAE013 TB98_AAE013,
       a.AAE036 TB98_AAE036,
       a.AAE019 TB98_AAE019,
       a.AAE020 TB98_AAE020,
       B.BAE011 ZZZ011,
       A.AAE114,
       A.AAE119,
       A.AAE136,
       A.AAE120

--alter view V_TB98 add constraint pk_V_TB98 primary key(ATB980) disable novalidate;
  FROM TB98 A, AB01 B, TB93 C
 WHERE A.ATB982 IN ('90')
   AND c.AAB001 = B.AAB001
   AND A.TKEY = C.ATB930;

CREATE OR REPLACE VIEW V_TB99 AS
SELECT B.ATB99Z,
       B.ATB990,
       B.ATB991,
       B.ATB992,
       B.ATB993,
       B.ATB994_1,
       B.ATB994_2,
       B.ATB994_3,
       B.ATB994_4,
       B.ATB994_5,
       B.ATB994_6,
       B.ATB994_7,
       B.ATB994_8,
       B.ATB994_9,
       B.ATB994_A,
       B.ATB994_B,
       B.ATB994,
       B.DSTATUS,
       B.AAE013,
       B.ATB995,
       B.ATB996,
       B.AAE136,
       B.AAE119,
       B.AAE120,
       B.AAE236,
       B.AAE219,
       B.AAE220,
       B.AAE336,
       B.AAE319,
       B.AAE320,
       B.AAE036,
       B.AAE011,
       B.AAE019,
       B.AAE020,
       B.ATB99Y,
       B.AAA030,
       B.AAA031,
       B.AAB004
--alter view V_TB99 add constraint pk_V_TB99 primary key(ATB990) disable novalidate;
  FROM TB99 B;

CREATE OR REPLACE VIEW V_TB9A AS
SELECT C.ATB9A0,
       c.UKEY,
       A.ATB960,
       A.ATB930,
       A.ATB931,
       A.AAB001,
       A.AAB004,
       A.AAA030,
       A.AAA031,
       A.ATC937,
       A.AAE002,
       A.ATB961,
       A.ATB962,
       A.ATB96Z,
       B.ATB970,
       B.ATB971, --到账金额
       B.ATB974, --到账时间
       B.AAE013   DZZY, --到账摘要
       b.ATB973,
       C.ATB9A1,
       C.DSTATUS,
       C.AAE011,
       C.AAE019,
       C.AAE036,
       C.AAE020,
       C.AAEA11,
       C.AAEA19,
       C.AAEA36,
       C.AAEA20,
       D.BAE011   ZZZ011,
       b.aab004   dzzt
--alter view V_TB9A add constraint pk_V_TB9A primary key(ATB9A0) disable novalidate;
  FROM TB96 A, TB97 B, TB9A C, AB01 D
 WHERE C.ATB9A2 = '1'
   AND A.ATB960 = C.UKEY
   AND B.ATB970 = C.ATB970
   AND A.AAB001 = D.AAB001;

CREATE OR REPLACE VIEW V_TB9A_GR AS
SELECT C.ATB9A0,
       c.UKEY,
       A.ATC930,
       A.ATB930,
       A.ATB931,
       A.AAB001,
       A.AAB004,
       A.ATC900,
       A.AAC001,
       A.AAC002,
       A.AAC003,
       D.AAA030,
       D.AAA031,
       A.ATC937,
       A.ATC931,
       A.ATC93X3,
       A.ATC93E,
       A.ATC93W,
       B.ATB970,
       B.ATB971, --到账金额
       B.ATB974, --到账时间
       B.AAE013    DZZY, --到账摘要
       b.ATB973,
       C.ATB9A1,
       C.DSTATUS,
       C.AAE011,
       C.AAE019,
       C.AAE036,
       C.AAE020,
       C.AAEA11,
       C.AAEA19,
       C.AAEA36,
       C.AAEA20,
       D.BAE011    ZZZ011
--alter view V_TB9A_GR add constraint pk_V_TB9A_GR primary key(ATB9A0) disable novalidate;
  FROM TC93 A, TB97 B, TB9A C, AB01 D
 WHERE C.ATB9A2 = '2'
   AND A.ATC930 = C.UKEY
   AND B.ATB970 = C.ATB970
   AND A.AAB001 = D.AAB001;

CREATE OR REPLACE VIEW V_TB9A_YCX AS
SELECT C.ATB9A0,
       c.UKEY,
       b.AAB004 DZZT,
       B.ATB970,
       B.ATB971, --到账金额
       B.ATB974, --到账时间
       B.AAE013   DZZY, --到账摘要
       b.ATB973,
       C.ATB9A1,
       C.DSTATUS,
       C.AAE011,
       C.AAE019,
       C.AAE036,
       C.AAE020,
       C.AAEA11,
       C.AAEA19,
       C.AAEA36,
       C.AAEA20,
       c.aae011   ZZZ011,
       c.aae013
--alter view V_TB9A_ycx add constraint pk_V_TB9A_ycx primary key(ATB9A0) disable novalidate;
  FROM TB97 B, TB9A C
 WHERE C.ATB9A2 = '3'
   AND B.ATB970 = C.ATB970;

CREATE OR REPLACE VIEW V_TC02_TC90 AS
SELECT atc900, --流水号
       aac002,--公民身份号码
       aac001,--个人编号
       aac003,--姓名
       aac004,--性别
       aac006,--出生日期
       aab004,--单位名称
       aab001,--单位编号
     (SELECT atc020 FROM TC02 WHERE atc900 = TC90.atc900) AS atc020--关联表主键
     FROM TC90;

CREATE OR REPLACE VIEW V_TC03_TC90 AS
SELECT atc900, --流水号
       aac002,--公民身份号码
       aac001,--个人编号
       aac003,--姓名
       aac004,--性别
       aac006,--出生日期
       aab004,--单位名称
       aab001,--单位编号
     (SELECT ATC030 FROM TC03 WHERE ATC900 = TC90.ATC900) AS ATC030--关联表主键
     FROM TC90;

CREATE OR REPLACE VIEW V_TC04 AS
SELECT A.BAE011 ZZZ011,
       C.BAZ001,
       C.BAZ002,
       C.ATC900,
       C.ATC040,
       C.ATC041,
       C.ATC042,
       C.AAE013,
       C.AAE011,
       C.AAE017,
       C.AAE036,
       C.AAE019,
       C.AAE020,
       C.AAE022,
       C.AAC001,
       C.AAC003,
       C.AAC002,
       C.ATB930,
       C.ATB931,
       C.AAC004,
       C.AAC006,
       C.AAE002,
       C.ATC90C,
       C.ATC90D,
       C.ATC042_DW,
       C.ATC042_GR,
       C.ATC043,
       C.AAE214,
       C.AAE211,
       C.AAE217,
       C.AAE236,
       C.AAE219,
       C.AAE220,
       C.AAE222
       --alter view v_tc04 add constraint pk_v_tc04 primary key(ATC040) disable novalidate;
  FROM AB01 A, TC90 B, TC04 C
 WHERE A.AAB001 = B.AAB001
   AND B.ATC900 = C.ATC900;

CREATE OR REPLACE VIEW V_TC8F AS
SELECT TC8F.ATC8F0, --主键
       TC8F.ATB930, --结算单元流水号
       TC8F.ATB931, --结算单元名称
       TC8F.AAB001, --单位编号
       TC8F.AAB004, --派遣单位名称
       TC8F.ATB934, --是否提前开票
       TC8F. ATB935, --开票类别
       TC8F.ATC8F1, -- 发票编号
       TC8F.ATC8F2, --开票金额合计
       TC8F.ATC8F3, --开票时间
       TC8F.ATC8F4, --开票人
       TC8F.AAE100, --有效标记
       TC8F.AAE013, --备注
       TC8F.AAE111, --作废操作人代码
       TC8F.AAE117, --作废操作机构代码
       TC8F.AAE136, --作废操作日期
       TC8F.AAE119, --作废操作人
       TC8F.AAE120, -- 作废操作机构
       TC8F.AAE122, --作废操作机构区划
       TC8F.AAE011, --经办人代码
       TC8F.AAE017, --经办机构代码
       TC8F.AAE036, -- 经办日期
       TC8F.AAE019, -- 经办人
       TC8F.AAE020, -- 经办机构
       TC8F.AAE022, --机构行政区划
       TC8F.ATC8F5, --发票是否已有到账对应
       TC8F.ATC8F6, --专票编号
       TC8F.ATC8F7, --专票金额
       TC8F.ATC8F8, --普票编号
       TC8F.ATC8F9, --普票金额
       TC8F.ATC8FA, --收据编号
       TC8F.ATC8FB, --收据金额
       '1' TYPE, --实际费用
       'TC8U' TABLENAME,
       (CASE
         WHEN (SELECT COUNT(1)
                 FROM TC8P
                WHERE TABLENAME = 'TC8T'
                  AND ATC8F0 = TC8F.ATC8F0) > 0 THEN
          '1'
         ELSE
          '0'
       END) FLAG,
 --alter view V_TC8F add constraint pk_V_TC8F primary key(ATC8F0) disable novalidate;
     (select aab00e from ab01 where aab001=tc8f.aab001) aab00e
  FROM TC8F, TC8P
 WHERE TC8F.AAE100 = '1'
   AND EXISTS (SELECT 1
          FROM TC8P
         WHERE TC8P.TABLENAME = 'TC8U'
           AND TC8P.ATC8F0 = TC8F.ATC8F0)
UNION
SELECT TC8F.ATC8F0, --主键
       TC8F.ATB930, --结算单元流水号
       TC8F.ATB931, --结算单元名称
       TC8F.AAB001, --单位编号
       TC8F.AAB004, --派遣单位名称
       TC8F.ATB934, --是否提前开票
       TC8F. ATB935, --开票类别
       TC8F.ATC8F1, -- 发票编号
       TC8F.ATC8F2, --开票金额合计
       TC8F.ATC8F3, --开票时间
       TC8F.ATC8F4, --开票人
       TC8F.AAE100, --有效标记
       TC8F.AAE013, --备注
       TC8F.AAE111, --作废操作人代码
       TC8F.AAE117, --作废操作机构代码
       TC8F.AAE136, --作废操作日期
       TC8F.AAE119, --作废操作人
       TC8F.AAE120, -- 作废操作机构
       TC8F.AAE122, --作废操作机构区划
       TC8F.AAE011, --经办人代码
       TC8F.AAE017, --经办机构代码
       TC8F.AAE036, -- 经办日期
       TC8F.AAE019, -- 经办人
       TC8F.AAE020, -- 经办机构
       TC8F.AAE022, --机构行政区划
       TC8F.ATC8F5, --发票是否已有到账对应
       TC8F.ATC8F6, --专票编号
       TC8F.ATC8F7, --专票金额
       TC8F.ATC8F8, --普票编号
       TC8F.ATC8F9, --普票金额
       TC8F.ATC8FA, --收据编号
       TC8F.ATC8FB, --收据金额
       '2' TYPE, --测算费用
       'TC8U_CS' TABLENAME,
       (CASE
         WHEN (SELECT COUNT(1)
                 FROM TC8P
                WHERE TABLENAME = 'TC8T'
                  AND ATC8F0 = TC8F.ATC8F0) > 0 THEN
          '1'
         ELSE
          '0'
       END) FLAG,
       (select aab00e from ab01 where aab001=tc8f.aab001) aab00e
  FROM TC8F
 WHERE TC8F.AAE100 = '1'
   AND EXISTS (SELECT 1
          FROM TC8P
         WHERE TC8P.TABLENAME = 'TC8U_CS'
           AND TC8P.ATC8F0 = TC8F.ATC8F0)
UNION
SELECT TC8F.ATC8F0, --主键
       TC8F.ATB930, --结算单元流水号
       TC8F.ATB931, --结算单元名称
       TC8F.AAB001, --单位编号
       TC8F.AAB004, --派遣单位名称
       TC8F.ATB934, --是否提前开票
       TC8F.       ATB935, --开票类别
       TC8F.ATC8F1, -- 发票编号
       TC8F.ATC8F2, --开票金额合计
       TC8F.ATC8F3, --开票时间
       TC8F.ATC8F4, --开票人
       TC8F.AAE100, --有效标记
       TC8F.AAE013, --备注
       TC8F.AAE111, --作废操作人代码
       TC8F.AAE117, --作废操作机构代码
       TC8F.AAE136, --作废操作日期
       TC8F.AAE119, --作废操作人
       TC8F.AAE120, -- 作废操作机构
       TC8F.AAE122, --作废操作机构区划
       TC8F.AAE011, --经办人代码
       TC8F.AAE017, --经办机构代码
       TC8F.AAE036, -- 经办日期
       TC8F.AAE019, -- 经办人
       TC8F.AAE020, -- 经办机构
       TC8F.AAE022, --机构行政区划
       TC8F.ATC8F5, --发票是否已有到账对应
       TC8F.ATC8F6, --专票编号
       TC8F.ATC8F7, --专票金额
       TC8F.ATC8F8, --普票编号
       TC8F.ATC8F9, --普票金额
       TC8F.ATC8FA, --收据编号
       TC8F.ATC8FB, --收据金额
       NULL        TYPE, --测算费用
       NULL        TABLENAME,
       NULL        FLAG,
       (select aab00e from ab01 where aab001=tc8f.aab001) aab00e
  FROM TC8F
 WHERE TC8F.AAE100 = '0';

CREATE OR REPLACE VIEW V_TC8I_LIST AS
SELECT TC8I.ATC8I1, --支出类别
       TC8I.BBB002, --支出银行
       TC8I.ATC8I2, -- 支出金额
       TC8I.ATC8I3, --支出时间
       TC8I.ATC8I4, --支出人
       TC8UMX.ATB930, --结算单元流水号
       TC8UMX.ATB931, --结算单元名称
       TC8UMX.AAB001, --单位编号
       TC8UMX.AAB004, --派遣单位名称
       TC8UMX.ATC931, --工资所属年月
       TC8UMX.ATC932, --社保所属年月
       TC8UMX.ATC937, --工资发放次数
       TC8UMX.AAE002, --费用清单月
       TC8I_LIST.AAE114, --审核标记
       TC8I_LIST.AAE111, --审核人代码
       TC8I_LIST.AAE117, --审核机构代码
       TC8I_LIST.AAE136, --审核日期
       TC8I_LIST.AAE119, --审核人
       TC8I_LIST.AAE120, --审核机构
       TC8I_LIST.AAE122, --审核行政区划
       TC8I_LIST.ID, --流水号
       TC8I_LIST.AAE011, --审核人代码
       TC8I_LIST.AAE017, --审核机构代码
       TC8I_LIST.AAE036, --审核日期
       TC8I_LIST.AAE019, --审核人
       TC8I_LIST.AAE020, --审核机构
       TC8I_LIST.AAE022, --审核行政区划
       TC8I_LIST.Money--使用金额
--ALTER VIEW V_TC8I_LIST ADD CONSTRAINT PK_V_TC8I_LIST PRIMARY KEY (ID) DISABLE NOVALIDATE;
  FROM TC8I, TC8I_LIST, TC8UMX
 WHERE TC8I.ATC8I0 = TC8I_LIST.ATC8I0
   AND TC8I_LIST.ID_1 = TC8UMX.ID;


CREATE OR REPLACE VIEW V_TC90 AS
SELECT TC90.ATC900,
       TC90.ATB930,
       TC90.ATC90X ATB931,
       TC90.ATB900,
       TC90.AAB001,
       TC90.ID,
       TC90.AAB004 AAB004,
       AB01.AAB00A AAB00A,
       AB01.AAB00E AAB00E,
       TC90.AAB001_1,
       TC90.ID_1,
       TC90.AAB004_1,
       TC90.AAC001,
       TC90.AAC003,
       TC90.AAC002,
       TC90.AAC004,
       TC90.AAC006,
       TC90.ATC901,
       TC90.AAB299,
       TC90.BAB305,
       TC90.AAC017,
       TC90.AAC011,
       TC90.AAC024,
       TC90.AAE006,
       TC90.AAC009,
       TC90.AAC005,
       TC90.AAC033,
       TC90.AAE005,
       TC90.AAC181,
       TC90.AAC180,
       TC90.AAC182,
       TC90.AAC183,
       TC90.AAC007,
       TC90.AAC015,
       TC90.AAC184,
       TC90.ACA111,
       TC90.ACA112,
       TC90.AAC014,
       TC90.BAC014,
       TC90.AAC185,
       TC90.AAC025,
       TC90.AAE008,
       TC90.AAE00D,
       TC90.ATC902,
       TC90.ATC90R,
       TC90.AAE009,
       TC90.AAE00A,
       TC90.AAC013,
       TC90.AAE00P,
       TC90.ATC903,
       TC90.ATC904,
       TC90.ATC905,
       TC90.ATC907,
       TC90.ATC908,
       TC90.ATC909,
       TC90.ATC90A,
       TC90.ATC90B,
       TC90.ATC90C,
       TC90.ATC90D,
       TC90.ATC90E,
       TC90.ATB904,
       TC90.ATC90F,
       TC90.ATC90G,
       TC90.ATC90H,
       TC90.AAA001,
       TC90.AAA002,
       TC90.AAA003,
       TC90.AAA004,
       TC90.AAA100,
       TC90.AAA101,
       TC90.AAA201,
       TC90.AAA203,
       TC90.AAA202,
       TC90.AAA301,
       TC90.AAA302,
       TC90.AAA303,
       TC90.AAA304,
       TC90.AAA305,
       TC90.AAA306,
       TC90.ATB90S,
       TC90.AAA401,
       TC90.AAA402,
       TC90.AAA403,
       TC90.AAA404,
       TC90.AAA405,
       TC90.AAA406,
       TC90.AAA407,
       TC90.BBB001,
       TC90.BBB002,
       TC90.AAE100,
       TC90.AAE011,
       TC90.AAE017,
       TC90.AAE036,
       TC90.AAE019,
       TC90.AAE020,
       TC90.AAE022,
       TC90.ATC90I,
       TC90.ATC90J,
       TC90.ATC90K,
       TC90.ATC90L,
       TC90.ATC90M,
       TC90.ATC90N,
       TC90.ATC90O,
       TC90.AAE013,
       TC90.BAE011,
       TC90.BAE017,
       TC90.BAE036,
       TC90.BAE019,
       TC90.BAE020,
       TC90.BAE022,
       TC90.CCC001,
       TC90.ATC90X,
       TC90.ATB903,
       TC90.ATC90P,
       TC90.ATC90Q,
       TC90.ATC90T1,
       TC90.ATC90T2,
       TC90.ATC90T3,
       TC90.ATC90T4,
       TC90.ATC90T5,
       TC90.ATC90T6,
       TC90.ATC90U,
       TC90.ATB910,
       TC90.ATB90R,
       TC90.AAA501,
       TC90.AAA503,
       TC90.AAA502,
       TC90.ATC90W,
       TC90.ATC9V1,
       TC90.ATB90AB,
       TC90.ATC90AA,
       TC90.ATC90AB,
       TC90.ATC90AC,
       TC90.ATC90AD,
       TC90.ATC90AE,
       TC90.ATC90AF,
       TC90.ATC90AG,
       TC90.ATC90AH,
       TC90.ATC90AI,
       TC90.ATC90AJ,
       TC90.ATC90AK,
       TC90.ATC90AL,
       TC90.ATC90AM,
       TC90.ATC90AN,
       TC90.ATC90AO,
       TC90.ATC90AP,
       TC90.ATC90AQ,
       TC90.ATC90AR,
       (SELECT ATB90AD FROM TB93 WHERE ATB930 = TC90.ATB930) ATB90AD,
       TC90.ATC90AS,
       TC90.ATC90AT,
       TC90.ATC90AU,
       TC90.ATC90AV,
       TC90.AAE00B,
       TC90.ATC9WC, --新增原因
       TC90.ATC90AW, --是否黑名单
       TC90.AAE002, --费用开始年月
       TC90.AAE003, --费用结束年月
       NULL AS ATC970,
       NULL AS ATC980,
       TC90.AAC012,
       TC90.ATB90RA, --合同备案状态
       TC90.AAA701, --合同报增年月
       TC90.AAA702, --合同报减年月
       TC90.ATC90PA, --医保状态
       TC90.AAA601, --医保报增年月
       TC90.AAA603, --医保参保年月
       TC90.AAA602, --医保金报减年月
       TC90.AAA005, --医保个人编号
       TC90.AAA110, --医保参保属地（代码）
       TC90.AAA111, --医保参保属地
       TC90.AAA120, --公积金参保属地（代码）
       TC90.AAA121, --公积金参保属地
       TC90.AAA308,
       AB01.BAE011 AAZ011,
       tc90.aac008,
       ab01.aaa030,
       ab01.aaa031

--alter view V_TC90 add constraint pk_V_TC90 primary key(ATC900) disable novalidate;
  FROM TC90, AB01
 WHERE TC90.AAB001 = AB01.AAB001;


CREATE OR REPLACE VIEW V_TC90_ADW AS
SELECT A.ATC900,
       B.AAA032,
       A.AAA001,
       A.AAC002,
       A.AAB001,
       A.ATB930,
       A.AAC003,
       A.AAA301,
       A.ATC90A,
       A.ATC90B,
       A.ATC90C,
       A.ATC90D,
       A.AAE100,
       A.ATB90R,
       A.AAE036,
       --alter view v_tc90_adw add constraint pk_v_tc90_adw primary key (ATC900) DISABLE NOVALIDATE
       A.ATC90X ATB931,
       A.AAB004,
       A.ATC904,
       A.AAC004,
       A.AAA004,
       A.AAA003,
       A.AAE005,
       A.ATC902,
       A.AAE008,
       A.AAE013,
       A.AAA202,
       A.AAC013,
       A.AAC009,
       A.AAA303
  FROM TC90 A,  V_AB01_AA03 B
 WHERE A.AAB001 = B.AAB001;

-- 380勘(补账): 原段 Oracle 残留语法(dryrun 实弹), 整体换 dev pg_get_viewdef 真身。
CREATE OR REPLACE VIEW V_TC90_DFGZ AS
 SELECT tc90.baz001,
    tc90.baz002,
    tc90.atc900,
    tc90.atb930,
    tc90.atb900,
    tc90.aab001,
    tc90.id,
    tc90.aab004,
    tc90.aab001_1,
    tc90.id_1,
    tc90.aab004_1,
    tc90.aac001,
    tc90.aac003,
    tc90.aac002,
    tc90.aac004,
    tc90.aac006,
    tc90.atc901,
    tc90.aab299,
    tc90.bab305,
    tc90.aac017,
    tc90.aac011,
    tc90.aac024,
    tc90.aae006,
    tc90.aac009,
    tc90.aac005,
    tc90.aac033,
    tc90.aae005,
    tc90.aac181,
    tc90.aac180,
    tc90.aac182,
    tc90.aac183,
    tc90.aac007,
    tc90.aac015,
    tc90.aac184,
    tc90.aca111,
    tc90.aca112,
    tc90.aac014,
    tc90.bac014,
    tc90.aac185,
    tc90.aac025,
    tc90.aae008,
    tc90.aae00d,
    tc90.atc902,
    tc90.atc90r,
    tc90.aae009,
    tc90.aae00a,
    tc90.aac013,
    tc90.aae00p,
    tc90.atc903,
    tc90.atc904,
    tc90.atc905,
    tc90.atc907,
    tc90.atc908,
    tc90.atc909,
    tc90.atc90a,
    tc90.atc90b,
    tc90.atc90c,
    tc90.atc90d,
    tc90.atc90e,
    tc90.atb904,
    tc90.atc90f,
    tc90.atc90g,
    tc90.atc90h,
    tc90.aaa001,
    tc90.aaa002,
    tc90.aaa003,
    tc90.aaa004,
    tc90.aaa100,
    tc90.aaa101,
    tc90.aaa201,
    tc90.aaa202,
    tc90.aaa301,
    tc90.aaa302,
    tc90.aaa303,
    tc90.aaa304,
    tc90.aaa305,
    tc90.aaa306,
    tc90.atb90s,
    tc90.aaa401,
    tc90.aaa402,
    tc90.aaa403,
    tc90.aaa404,
    tc90.aaa405,
    tc90.aaa406,
    tc90.aaa407,
    ( SELECT ac01.bbb001
           FROM ac01
          WHERE ac01.aac001 = tc90.aac001) AS bbb001,
    tc90.aae100,
    tc90.aae011,
    tc90.aae017,
    tc90.aae036,
    tc90.aae019,
    tc90.aae020,
    tc90.aae022,
    tc90.atc90i,
    tc90.atc90j,
    tc90.atc90k,
    tc90.atc90l,
    tc90.atc90m,
    tc90.atc90n,
    tc90.atc90o,
    tc90.aae013,
    tc90.bae011,
    tc90.bae017,
    tc90.bae036,
    tc90.bae019,
    tc90.bae020,
    tc90.bae022,
    tc90.ccc001,
    tc90.atc90x,
    tc90.atb903,
    tc90.atc90p,
    tc90.atc90q,
    tc90.atc90t1,
    tc90.atc90t2,
    tc90.atc90t3,
    tc90.atc90t4,
    tc90.atc90t5,
    tc90.atc90t6,
    tc90.atc90u,
    tc90.atb910,
    tc90.atb90r,
    tc90.aaa501,
    tc90.aaa502,
    tc90.atc90w,
    tc90.atc9v1,
    tc90.atb90ab,
    tc90.atc90aa,
    tc90.atc90ab,
    tc90.atc90ac,
    tc90.atc90ad,
    tc90.atc90ae,
    tc90.atc90af,
    tc90.atc90ag,
    tc90.atc90ah,
    tc90.atc90ai,
    tc90.atc90aj,
    tc90.atc90ak,
    tc90.atc90al,
    tc90.atc90am,
    tc90.atc90an,
    tc90.atc90ao,
    tc90.atc90ap,
    tc90.atc90aq,
    tc90.atc90ar,
    tc90.atb90ad,
    tc90.atc90as,
    tc90.atc90at,
    tc90.atc90au,
    tc90.atc90av,
    tc90.aae00b,
    tc90.atc9wc,
    tc90.atc90aw,
    tc90.aae002,
    tc90.aae003,
    tb93.atb931,
    tb93.bbb002,
    ( SELECT ab01.aab00e
           FROM ab01
          WHERE ab01.aab001 = tc90.aab001) AS aab00e
   FROM tc90,
    tb93
  WHERE tb93.atb930 = tc90.atb930 AND tb93.atb90y::text = '1'::text AND (tc90.atc900 IN ( SELECT tc93.atc900
           FROM tc93
          WHERE tc93.aae001 = to_char(now(), 'YYYYMM'::text)::numeric));
;

CREATE OR REPLACE VIEW V_TC90_DZH AS
SELECT A.AAE00M,
       T.BAZ001,
       T.BAZ002,
       T.ATC900,
       T.ATB930,
       T.ATB900,
       T.AAB001,
       T.ID,
       T.AAB004,
       T.AAB001_1,
       T.ID_1,
       T.AAB004_1,
       T.AAC001,
       T.AAC003,
       T.AAC002,
       T.AAC004,
       T.AAC006,
       T.ATC901,
       T.AAB299,
       T.BAB305,
       T.AAC017,
       T.AAC011,
       T.AAC024,
       T.AAE006,
       T.AAC009,
       T.AAC005,
       T.AAC033,
       T.AAE005,
       T.AAC181,
       T.AAC180,
       T.AAC182,
       T.AAC183,
       T.AAC007,
       T.AAC015,
       T.AAC184,
       T.ACA111,
       T.ACA112,
       T.AAC014,
       T.BAC014,
       T.AAC185,
       T.AAC025,
       T.AAE008,
       T.AAE00D,
       T.ATC902,
       T.ATC90R,
       T.AAE009,
       T.AAE00A,
       T.AAC013,
       T.AAE00P,
       T.ATC903,
       T.ATC904,
       T.ATC905,
       T.ATC907,
       T.ATC908,
       T.ATC909,
       T.ATC90A,
       T.ATC90B,
       T.ATC90C,
       T.ATC90D,
       T.ATC90E,
       T.ATB904,
       T.ATC90F,
       T.ATC90G,
       T.ATC90H,
       T.AAA001,
       T.AAA002,
       T.AAA003,
       T.AAA004,
       T.AAA100,
       T.AAA101,
       T.AAA201,
       T.AAA202,
       T.AAA301,
       T.AAA302,
       T.AAA303,
       T.AAA304,
       T.AAA305,
       T.AAA306,
       T.ATB90S,
       T.AAA401,
       T.AAA402,
       T.AAA403,
       T.AAA404,
       T.AAA405,
       T.AAA406,
       T.AAA407,
       T.BBB001,
       T.BBB002,
       T.AAE100,
       T.AAE011,
       T.AAE017,
       T.AAE036,
       T.AAE019,
       T.AAE020,
       T.AAE022,
       T.ATC90I,
       T.ATC90J,
       T.ATC90K,
       T.ATC90L,
       T.ATC90M,
       T.ATC90N,
       T.ATC90O,
       T.AAE013,
       T.BAE011,
       T.BAE017,
       T.BAE036,
       T.BAE019,
       T.BAE020,
       T.BAE022,
       T.CCC001,
       T.ATC90X,
       T.ATB903,
       T.ATC90P,
       T.ATC90Q,
       T.ATC90T1,
       T.ATC90T2,
       T.ATC90T3,
       T.ATC90T4,
       T.ATC90T5,
       T.ATC90T6,
       T.ATC90U,
       T.ATB910,
       T.ATB90R,
       T.AAA501,
       T.AAA502,
       T.ATC90W,
       T.ATC9V1,
       T.ATB90AB,
       T.ATC90AA,
       T.ATC90AB,
       T.ATC90AC,
       T.ATC90AD,
       T.ATC90AE,
       T.ATC90AF,
       T.ATC90AG,
       T.ATC90AH,
       T.ATC90AI,
       T.ATC90AJ,
       T.ATC90AK,
       --alter view V_TC90_DZH add constraint pk_V_TC90_DZH primary key (aTC900) DISABLE NOVALIDATE
       T.ATC90AL,
       T.ATC90AM,
       T.ATC90AN,
       T.ATC90AO,
       T.ATC90AP,
       T.ATC90AQ,
       T.ATC90AR,
       T.ATB90AD,
       T.ATC90AS,
       T.ATC90AT,
       T.ATC90AU,
       T.ATC90AV,
       T.AAE00B,
       T.ATC9WC,
       T.ATC90AW,
       B.ATB931,
       C.AAB00A,
       to_char(t.aae036,'yyyymm') ny,
       t.aac008
  FROM AC01 A, TC90 T, TB93 B, TB90 C
 WHERE A.AAC001 = T.AAC001
   AND T.ATB930 = B.ATB930
   AND C.ATB900 = T.ATB900;

CREATE OR REPLACE VIEW V_TC90_DZH2 AS
SELECT A.AAE00M,
       T.BAZ001,
       T.BAZ002,
       T.ATC900,
       T.ATB930,
       T.ATB900,
       T.AAB001,
       T.ID,
       T.AAB004,
       T.AAB001_1,
       T.ID_1,
       T.AAB004_1,
       T.AAC001,
       T.AAC003,
       T.AAC002,
       T.Atc90ax,
       T.AAC004,
       T.AAC006,
       T.ATC901,
       T.AAB299,
       T.BAB305,
       T.AAC017,
       T.AAC011,
       T.AAC024,
       T.AAE006,
       T.AAC009,
       T.AAC005,
       T.AAC033,
       T.AAE005,
       T.AAC181,
       T.AAC180,
       T.AAC182,
       T.AAC183,
       T.AAC007,
       T.AAC015,
       T.AAC184,
       T.ACA111,
       T.ACA112,
       T.AAC014,
       T.BAC014,
       T.AAC185,
       T.AAC025,
       T.AAE008,
       T.AAE00D,
       T.ATC902,
       T.ATC90R,
       (select max(atc978) from tc97 where atc977='1' and aac002 =t.aac002) AAE009,
       T.AAE00A,
       T.AAC013,
       T.AAE00P,
       T.ATC903,
       T.ATC904,
       T.ATC905,
       T.ATC907,
       T.ATC908,
       T.ATC909,
       T.ATC90A,
       T.ATC90B,
       T.ATC90C,
       T.ATC90D,
       T.ATC90E,
       T.ATB904,
       T.ATC90F,
       T.ATC90G,
       T.ATC90H,
       T.AAA001,
       T.AAA002,
       T.AAA005,
       T.AAA004,
       T.AAA100,
       T.AAA101,
       T.AAA110,
       T.AAA111,
       T.AAA120,
       T.AAA121,
       T.AAA201,
       T.AAA202,
       CASE
         WHEN T.AAA301 IS NOT NULL THEN
          FUN_缴费基数(PRM_BX     => '1',
                   PRM_AAE002 => TO_CHAR(CURRENT_TIMESTAMP, 'yyyymm'),
                   PRM_AAA100 => T.AAA100,
                   PRM_JS     => T.ATC905)
         ELSE
          NULL
       END AAA301,
       CASE
         WHEN T.AAA302 IS NOT NULL THEN
          FUN_缴费基数(PRM_BX     => '2',
                   PRM_AAE002 => TO_CHAR(CURRENT_TIMESTAMP, 'yyyymm'),
                   PRM_AAA100 => T.AAA110,
                   PRM_JS     => T.AAA302)
         ELSE
          NULL
       END AAA302,
       CASE
         WHEN T.AAA303 IS NOT NULL THEN
          FUN_缴费基数(PRM_BX     => '3',
                   PRM_AAE002 => TO_CHAR(CURRENT_TIMESTAMP, 'yyyymm'),
                   PRM_AAA100 => T.AAA120,
                   PRM_JS     => T.AAA303)
         ELSE
          NULL
       END AAA303,
       T.AAA304,
       CASE
         WHEN T.AAA305 IS NOT NULL THEN
          FUN_缴费基数(PRM_BX     => '4',
                   PRM_AAE002 => TO_CHAR(CURRENT_TIMESTAMP, 'yyyymm'),
                   PRM_AAA100 => T.AAA130,
                   PRM_JS     => T.AAA305)
         ELSE
          NULL
       END AAA305,
       T.AAA306,
       T.ATB90S,
       T.AAA401,
       T.AAA402,
       T.AAA403,
       T.AAA404,
       T.AAA405,
       T.AAA406,
       T.AAA407,
       T.BBB001,
       T.BBB002,
       T.AAE100,
       T.AAE011,
       T.AAE017,
       T.AAE036,
       T.AAE019,
       T.AAE020,
       T.AAE022,
       T.ATC90I,
       T.ATC90J,
       T.ATC90K,
       T.ATC90L,
       T.ATC90M,
       T.ATC90N,
       T.ATC90O,
       T.AAE013,
       T.BAE011,
       T.BAE017,
       T.BAE036,
       T.BAE019,
       T.BAE020,
       T.BAE022,
       T.CCC001,
       T.ATC90X,
       T.ATB903,
       T.ATC90P,
       T.ATC90PA,
       T.ATC90Q,
       T.ATC90T1,
       T.ATC90T2,
       T.ATC90T3,
       T.ATC90T4,
       T.ATC90T5,
       T.ATC90T6,
       T.ATC90U,
       T.ATB910,
       T.ATB90R,
       T.AAA501,
       T.AAA502,
       T.AAA601,
       T.AAA602,
       T.ATC90W,
       T.ATC9V1,
       T.ATB90AB,
       T.ATC90AA,
       T.ATC90AB,
       T.ATC90AC,
       T.ATC90AD,
       T.ATC90AE,
       T.ATC90AF,
       T.ATC90AG,
       T.ATC90AH,
       T.ATC90AI,
       T.ATC90AJ,
       T.ATC90AK,
       --alter view V_TC90_DZH2 add constraint pk_V_TC90_DZH2 primary key (aTC900) DISABLE NOVALIDATE
       T.ATC90AL,
       T.ATC90AM,
       T.ATC90AN,
       T.ATC90AO,
       T.ATC90AP,
       T.ATC90AQ,
       T.ATC90AR,
       T.ATB90AD,
       T.ATC90AS,
       T.ATC90AT,
       T.ATC90AU,
       T.ATC90AV,
       T.AAE00B,
       T.ATC9WC,
       T.ATC90AW,
       T.AAC012,
       B.ATB931,
       to_char(t.aae036,'yyyymm') ny,
       T.AAA203,
       T.AAA204,
       T.AAA503,
       T.AAA504,
       T.AAA603,
       T.AAA604,
       T.Zynum,
       T.Jynum,
       t.aac008,
       d.aaa030,
       d.aaa031,
       d.bae011 zzz011,
       t.atc90pb,
       t.aaa901,
       t.aaa902,
       t.aaa903,
       t.aaa904,
       t.aaa908,
       t.aaa909,
       t.aaa130,
       t.aaa131,
       t.aaa009,
       (SELECT AAB00E FROM AB01 WHERE aab001 = T.aab001) AAB00E,
       /*NVL( (SELECT to_char(Bae036,'yyyymm') FROM TB91 WHERE ATB910=T.ATB910 AND ATB911 in ('20','23')),T.AAE002) ny2,*/
       (CASE WHEN t.atb90r='3' THEN t.aae002 WHEN t.atb90r='5' THEN t.aae003 ELSE NULL END) ny2,
       (SELECT AAB00A FROM AB01 WHERE aab001 = T.aab001) AAB00A,
       (select case when count(1)>0 then '有' else '无' end from tc90_zz where aac002=T.aac002 ) as atc90zz,
       (select case when count(1)>0 then '有' else '无' end from tc98 where atc970 in (select atc970 from tc97 where aac001=T.aac001) and  atc985='1')as atc980

  FROM AC01 A, TC90 T, TB93 B, TB90 C,AB01 D
 WHERE A.AAC001 = T.AAC001
   AND T.ATB930 = B.ATB930
   AND C.ATB900 = T.ATB900
   AND t.aab001=d.aab001;


CREATE OR REPLACE VIEW V_TC90_LIST AS
SELECT TC90.ATC900 IKEY,
       TC90.ATC900,
       TC90.ATB930,
       A.ATB931,
       TC90.ATB900,
       TC90.AAB001,
       TC90.ID,
       B.AAB004,
       B.AAB00A,
       b.aaa030,
       B.AAA031,
       TC90.AAB001_1,
       TC90.AAB004_1,
       TC90.ID_1,
       TC90.AAC001,
       TC90.AAC003,
       TC90.AAC002,
       TC90.AAC004,
       TC90.AAC006,
       TC90.ATC901,
       TC90.AAB299,
       TC90.BAB305,
       TC90.AAC017,
       TC90.AAC011,
       TC90.AAC024,
       TC90.AAE006,
       TC90.AAC009,
       TC90.AAC005,
       TC90.AAC033,
       TC90.AAE005,
       TC90.AAC181,
       TC90.AAC180,
       TC90.AAC182,
       TC90.AAC183,
       TC90.AAC007,
       TC90.AAC015,
       TC90.AAC184,
       TC90.ACA111,
       TC90.ACA112,
       TC90.AAC014,
       TC90.BAC014,
       TC90.AAC185,
       TC90.AAC025,
       TC90.AAE008,
       TC90.AAE00D,
       TC90.ATC902,
       TC90.ATC90R,
       TC90.AAE009,
       TC90.AAE00A,
       TC90.AAC013,
       TC90.AAE00P,
       TC90.ATC903,
       TC90.ATC904,
       TC90.ATC905,
       TC90.ATC907,
       TC90.ATC908,
       TC90.ATC909,
       TC90.ATC90A,
       TC90.ATC90B,
       TC90.ATC90C,
       TC90.ATC90D,
       TC90.ATC90E,
       TC90.ATB904,
       TC90.ATC90F,
       TC90.ATC90G,
       TC90.ATC90H,
       TC90.AAA001,
       TC90.AAA002,
       TC90.AAA003,
       TC90.AAA004,
       TC90.AAA100,
       TC90.AAA101,
       TC90.AAA110,
       TC90.AAA111,
       TC90.AAA120,
       TC90.AAA121,
       TC90.AAA201,
       TC90.AAA202,
       TC90.AAA301,
       TC90.AAA302,
       TC90.AAA303,
       TC90.AAA304,
       TC90.AAA305,
       TC90.AAA306,
       TC90.ATB90S,
       TC90.AAA401,
       TC90.AAA402,
       TC90.AAA403,
       TC90.AAA404,
       TC90.AAA405,
       TC90.AAA406,
       TC90.AAA407,
       TC90.BBB001,
       TC90.BBB002,
       TC90.AAE100,
       TC90.AAE011,
       TC90.AAE017,
       TC90.AAE036,
       TC90.AAE019,
       TC90.AAE020,
       TC90.AAE022,
       TC90.ATC90I,
       TC90.ATC90J,
       TC90.ATC90K,
       TC90.ATC90L,
       TC90.ATC90M,
       TC90.ATC90N,
       TC90.ATC90O,
       TC90.AAE013,
       TC90.BAE011,
       TC90.BAE017,
       TC90.BAE036,
       TC90.BAE019,
       TC90.BAE020,
       TC90.BAE022,
       TC90.CCC001,
       TC90.ATC90X,
       TC90.ATB903,
       TC90.ATC90P,
       TC90.ATC90Q,
       TC90.ATC90T1,
       TC90.ATC90T2,
       TC90.ATC90T3,
       TC90.ATC90T4,
       TC90.ATC90T5,
       TC90.ATC90T6,
       TC90.ATC90U,
       TC90.ATB910,
       TC90.ATB90R,
       TC90.AAA501,
       TC90.AAA502,
       TC90.AAA601,
       TC90.AAA602,
       TC90.ATC90W,
       TC90.ATC9V1,
       TC90.ATB90AB,
       TC90.ATC90AA,
       TC90.ATC90AB,
       TC90.ATC90AC,
       TC90.ATC90AD,
       TC90.ATC90AE,
       TC90.ATC90AF,
       TC90.ATC90AG,
       TC90.ATC90AH,
       TC90.ATC90AI,
       TC90.ATC90AJ,
       TC90.ATC90AK,
       TC90.ATC90AL,
       TC90.ATC90AM,
       TC90.ATC90AN,
       TC90.ATC90AO,
       TC90.ATC90AP,
       TC90.ATC90AQ,
       TC90.ATC90AR,
       TC90.ATB90AD,
       TC90.ATC90AS,
       TC90.ATC90AT,
       TC90.ATC90AU,
       TC90.ATC90AV,
       TC90.AAE00B,
       TC90.ATC9WC, --新增原因
       TC90.ATC90AW, --是否黑名单
       TC90.AAE002, --费用开始年月
       TC90.AAE003, --费用结束年月
       TC90.ATB90B, --个人承担服务费月标准（元/人）
       TC90.ATB90A, --单位服务费月标准（元/人）
       TC90.AAA408, --是否参加大额医疗保险
       TC90.AAA801, --大额医疗缴纳至
       TC90.ATC90ZA, --工会会费扣除
       TC90.ATC90ZB, --是否参加工会
       TC90.AAA803, --大额医疗承担方式
       TC90.AAA203, --社保参保年月
       TC90.AAA204, --社保停保年月
       TC90.AAA503, --公积金参保年月
       TC90.AAA504, --公积金停保年月
       TC90.AAA603, --医保参保年月
       TC90.AAA604, --医保停保年月
       TC90.AAC008, --个人状态
       TC90.AAC012, --个人身份
       TC90.ATB90C,
       (CASE
         WHEN (AAA401 = '1' AND AAA201 < AAE002) OR
              (AAA402 = '1' AND AAA601 < AAE002) OR
              (AAA407 = '1' AND AAA501 < AAE002) THEN
          '1'
         ELSE
          '0'
       END) IFBJBX,
       b.bae011 zzz011

--alter view v_tc90_list add constraint pk_v_tc90_list primary key(ikey) disable novalidate;
  FROM TC90 TC90, TB93 A, AB01 B
 WHERE TC90.ATB930 = A.ATB930
   AND A.AAB001 = B.AAB001;

CREATE OR REPLACE VIEW V_TC90_MAX AS
select BAZ001,BAZ002,ATC900,ATB930,ATB900,AAB001,ID,AAB004,AAB001_1,ID_1,AAB004_1,AAC001,AAC003,AAC002,AAC004,AAC006,ATC901,AAB299,BAB305,AAC017,AAC011,AAC024,AAE006,AAC009,AAC005,AAC033,AAE005,AAC181,AAC180,AAC182,AAC183,AAC007,AAC015,AAC184,ACA111,ACA112,AAC014,BAC014,AAC185,AAC025,AAE008,AAE00D,ATC902,ATC90R,AAE009,AAE00A,AAC013,AAE00P,ATC903,ATC904,ATC905,ATC907,ATC908,ATC909,ATC90A,ATC90B,ATC90C,ATC90D,ATC90E,ATB904,ATC90F,ATC90G,ATC90H,AAA001,AAA002,AAA003,AAA004,AAA100,AAA101,AAA201,AAA202,AAA301,AAA302,AAA303,AAA304,AAA305,AAA306,ATB90S,AAA401,AAA402,AAA403,AAA404,AAA405,AAA406,AAA407,BBB001,BBB002,AAE100,AAE011,AAE017,AAE036,AAE019,AAE020,AAE022,ATC90I,ATC90J,ATC90K,ATC90L,ATC90M,ATC90N,ATC90O,AAE013,BAE011,BAE017,BAE036,BAE019,BAE020,BAE022,CCC001,ATC90X,ATB903,ATC90P,ATC90Q,ATC90T1,ATC90T2,ATC90T3,ATC90T4,ATC90T5,ATC90T6,ATC90U,ATB910,ATB90R,AAA501,AAA502,ATC90W,ATC9V1,ATB90AB,ATC90AA,ATC90AB,ATC90AC,ATC90AD,ATC90AE,ATC90AF,ATC90AG,ATC90AH,ATC90AI,ATC90AJ,ATC90AK,ATC90AL,ATC90AM,ATC90AN,ATC90AO,ATC90AP,ATC90AQ,ATC90AR,ATB90AD,ATC90AS,ATC90AT,ATC90AU,ATC90AV,AAE00B,ATC9WC,ATC90AW,AAE002,AAE003--alter view V_TC90_MAX add constraint PK_V_TC90_MAX primary key(atc900) disable novalidate;
  FROM TC90
 WHERE ATC900 IN (SELECT MAX(ATC900) FROM TC90 GROUP BY AAC001);

CREATE OR REPLACE VIEW V_TC90_QPKG AS
SELECT A.BAZ001,
       A.BAZ002,
       A.ATC900,
       A.ATB930,
       A.ATB900,
       A.AAB001,
       A.ID,
       A.AAB004,
       A.AAB001_1,
       A.ID_1,
       A.AAB004_1,
       A.AAC001,
       A.AAC003,
       A.AAC002,
       A.AAC004,
       A.AAC006,
       A.ATC901,
       A.AAB299,
       A.BAB305,
       A.AAC017,
       A.AAC011,
       A.AAC024,
       A.AAE006,
       A.AAC009,
       A.AAC005,
       A.AAC033,
       A.AAE005,
       A.AAC181,
       A.AAC180,
       A.AAC182,
       A.AAC183,
       A.AAC007,
       A.AAC015,
       A.AAC184,
       A.ACA111,
       A.ACA112,
       A.AAC014,
       A.BAC014,
       A.AAC185,
       A.AAC025,
       A.AAE008,
       A.AAE00D,
       A.ATC902,
       A.ATC90R,
       A.AAE009,
       A.AAE00A,
       A.AAC013,
       A.AAE00P,
       A.ATC903,
       A.ATC904,
       A.ATC905,
       A.ATC907,
       A.ATC908,
       A.ATC909,
       A.ATC90A,
       A.ATC90B,
       A.ATC90C,
       A.ATC90D,
       A.ATC90E,
       A.ATB904,
       A.ATC90F,
       A.ATC90G,
       A.ATC90H,
       A.AAA001,
       A.AAA002,
       A.AAA003,
       A.AAA004,
       A.AAA100,
       A.AAA101,
       A.AAA201,
       A.AAA202,
       A.AAA301,
       A.AAA302,
       A.AAA303,
       A.AAA304,
       A.AAA305,
       A.AAA306,
       A.ATB90S,
       A.AAA401,
       A.AAA402,
       A.AAA403,
       A.AAA404,
       A.AAA405,
       A.AAA406,
       A.AAA407,
       A.BBB001,
       A.BBB002,
       A.AAE100,
       A.AAE011,
       A.AAE017,
       A.AAE036,
       A.AAE019,
       A.AAE020,
       A.AAE022,
       A.ATC90I,
       A.ATC90J,
       A.ATC90K,
       A.ATC90L,
       A.ATC90M,
       A.ATC90N,
       A.ATC90O,
       A.AAE013,
       A.BAE011,
       A.BAE017,
       A.BAE036,
       A.BAE019,
       A.BAE020,
       A.BAE022,
       A.CCC001,
       A.ATC90X,
       A.ATB903,
       A.ATC90P,
       A.ATC90Q,
       A.ATC90T1,
       A.ATC90T2,
       A.ATC90T3,
       A.ATC90T4,
       A.ATC90T5,
       A.ATC90T6,
       A.ATC90U,
       A.ATB910,
       A.ATB90R,
       A.AAA501,
       A.AAA502,
       A.ATC90W,
       A.ATC9V1,
       A.ATB90AB,
       A.ATC90AA,
       A.ATC90AB,
       A.ATC90AC,
       A.ATC90AD,
       A.ATC90AE,
       A.ATC90AF,
       A.ATC90AG,
       A.ATC90AH,
       A.ATC90AI,
       A.ATC90AJ,
       A.ATC90AK,
       A.ATC90AL,
       A.ATC90AM,
       A.ATC90AN,
       A.ATC90AO,
       A.ATC90AP,
       A.ATC90AQ,
       A.ATC90AR,
       A.ATB90AD,
       A.ATC90AS,
       A.ATC90AT,
       A.ATC90AU,
       A.ATC90AV,
       A.AAE00B,
       A.ATC9WC,
       A.ATC90AW,
       A.AAE002,
       A.AAE003,
       A.AAC012,
       A.ATB90RA,
       A.AAA701,
       A.AAA702,
       A.ATC90PA,
       A.AAA601,
       A.AAA602,
       A.AAA005,
       A.AAA110,
       A.AAA111,
       A.AAA120,
       A.AAA121,
       A.AAA308,
       A.ATC90AX,
       A.ATB90C,
       A.ATB90A,
       A.ATB90B,
       A.AAA408,
       A.AAA801,
       A.ATC90ZA,
       A.ATC90ZB,
       A.AAA803 aaa803_tc90 ,
       A.AAA203,
       A.AAA204,
       A.AAA503,
       A.AAA504,
       A.AAA603,
       A.AAA604,
       A.AAC008,
       A.AAA605,
       A.AAA208,
       A.AAA508,
       A.AAA608,
       A.AAA209,
       A.AAA509,
       A.AAA609,
       A.ZYNUM,
       A.JYNUM,
       B.AAA030,
       B.AAA031,
       C.ATB931,
       c.Aaa803 aaa803_tb93,a.ATC90PB,
       AAA901,
       AAA902,
       AAA009,
       AAA130,
       AAA131,
       AAA903,
       AAA904,
       AAA908,
       AAA909
  FROM TC90 A, AB01 B, TB93 C
 WHERE A.AAB001 = B.AAB001
   AND A.ATB930 = C.ATB930;

-- 380勘(补账): 原段 Oracle 残留语法(dryrun 实弹), 整体换 dev pg_get_viewdef 真身。
CREATE OR REPLACE VIEW V_TC90_TB90_TB93 AS
 SELECT tc90.atc900,
    tc90.aac001,
    tc90.aac002,
    tc90.aac003,
    tc90.aac004,
    tc90.aac006,
    tc90.atc901,
    tc90.aab299,
    tc90.bab305,
    tc90.aac017,
    tc90.aac011,
    tc90.aac024,
    tc90.aac009,
    tc90.aac005,
    tc90.aae005,
    tc90.aac007,
    tc90.atc902,
    tc90.aae009,
    tc90.aae00a,
    tc90.aae00p,
    tc90.atc904,
    tc90.atc907,
    tc90.atc908,
    tc90.atc909,
    tc90.atc90a,
    tc90.atc90b,
    tc90.atc90c,
    tc90.atc90d,
    tc90.atc90f,
    tc90.aae002,
    tc90.atb90r AS atb90r_1,
    tb90.aab004,
    tb90.aab001,
    tb90.atb900,
    tb90.atb903,
    tb90.atb904,
    tb90.atb905,
    tb90.atb906,
    tb90.atb907,
    tb90.aae100,
    tb93.atb90d,
    tb93.atb90e,
    tb93.atb90f,
    tb93.atb90g,
    tb93.atb90h,
    tb93.atb90i,
    tb93.atb90j,
    tb93.aab301,
    tb93.aaa021,
    tb93.aab311,
    tb93.aaa121,
    tb93.aab321,
    tb93.aaa221,
    tb90.atb90k,
    tb90.atb90l,
    tb90.atb90m,
    tb90.atb90n,
    tb90.atb90o,
    tb90.atb90p,
    tb90.atb90r,
    tb93.atb90s,
    tb90.atb90t,
    tb93.atb930,
    tb93.atb931,
    tb93.bbb002,
    tb93.atb932,
    tb93.atb933,
    tb93.atb934,
    tb93.atb935,
    tb93.atb936,
    tb93.atb937,
    tb93.atb938,
    tb93.aae006,
    tb93.atb90ac,
    tb93.atb939,
    tb93.atb90y,
    tb93.atb90aa,
    tb93.atb90ab,
    tb93.atb90c,
    tb93.atb90a,
    tb93.atb90b,
    tb93.atb90z,
    tb93.atb90ad,
    tb93.atb90ae,
    tb93.atb90af,
    ab01.aaa030,
    ab01.aaa031,
    ab01.bae011 AS zzz011,
    tc90.atc90p,
    tc90.atc90pa,
    tc90.atc90pb,
    tc90.atc90w
   FROM tb90,
    tb93,
    tc90,
    ab01
  WHERE tb93.atb900 = tb90.atb900 AND tc90.atb900 = tb90.atb900 AND tc90.atb930 = tb93.atb930 AND tc90.aab001 = ab01.aab001 AND tb90.bae_void::text = '0'::text;
;
CREATE OR REPLACE VIEW V_TC90_ZB AS
SELECT A.ATC900,
       B.AAB00E,
       --alter view v_tc90_zb add constraint pk_v_tc90_zb primary key (atc900) DISABLE NOVALIDATE
       C.ATB931
  FROM TC90 A, AB01 B, TB93 C
 WHERE A.AAB001 = B.AAB001
   AND A.ATB930 = C.ATB930
   AND B.AAB001 = C.AAB001;

CREATE OR REPLACE VIEW V_TC90_ZZ AS
SELECT TC90.ATC900,
       TC90.ATB930,
       TC90.ATC90X   ATB931,
       TC90.ATB900,
       TC90.AAB001,
       TC90.ID,
       TC90.AAB004   AAB004,
       AB01.AAB00A   AAB00A,
       AB01.AAB00E   AAB00E,
       TC90_ZZ.AAB001_1,
       TC90.ID_1,
       TC90_ZZ.AAB004_1,
       TC90.AAC001,
       TC90.AAC003,
       TC90.AAC002,
       TC90.AAC004,
       TC90.AAC006,
       TC90.ATC901,
       TC90.AAB299,
       TC90.BAB305,
       TC90.AAC017,
       TC90.AAC011,
       TC90.AAC024,
       TC90.AAE006,
       TC90.AAC009,
       TC90.AAC005,
       TC90.AAC033,
       TC90.AAE005,
       TC90.AAC181,
       TC90.AAC180,
       TC90.AAC182,
       TC90.AAC183,
       TC90.AAC007,
       TC90.AAC015,
       TC90.AAC184,
       TC90.ACA111,
       TC90.ACA112,
       TC90.AAC014,
       TC90.BAC014,
       TC90.AAC185,
       TC90.AAC025,
       TC90.AAE008,
       TC90.AAE00D,
       TC90.ATC902,
       TC90.ATC90R,
       (select max(atc978) from tc97 where atc977='1' and aac001 =TC90.aac001) AAE009,
       TC90.AAE00A,
       TC90.AAC013,
       TC90.AAE00P,
       TC90.ATC903,
       TC90.ATC904,
       TC90.ATC905,
       TC90.ATC907,
       TC90.ATC908,
       (SELECT ATB904 FROM TB90 WHERE ATB900=TC90.ATB900) ATC909,
       TC90.ATC90A,
       TC90.ATC90B,
       TC90.ATC90C,
       TC90.ATC90D,
       TC90.ATC90E,
       TC90.ATB904,
       TC90.ATC90F,
       TC90.ATC90G,
       TC90.ATC90H,
       TC90.AAA001,
       TC90.AAA002,
       TC90.AAA003,
       TC90.AAA004,
       TC90.AAA100,
       TC90.AAA101,
       TC90.AAA201,
       TC90.AAA202,
       TC90.AAA301,
       TC90.AAA302,
       TC90.AAA303,
       TC90.AAA304,
       TC90.AAA305,
       TC90.AAA306,
       TC90.ATB90S,
       TC90.AAA401,
       TC90.AAA402,
       TC90.AAA403,
       TC90.AAA404,
       TC90.AAA405,
       TC90.AAA406,
       TC90.AAA407,
       TC90.BBB001,
       TC90.BBB002,
       TC90.AAE100,
       TC90.AAE011,
       TC90.AAE017,
       TC90.AAE036,
       TC90.AAE019,
       TC90.AAE020,
       TC90.AAE022,
       TC90_ZZ.ATC90I,
       TC90.ATC90J,
       TC90.ATC90K,
       TC90.ATC90L,
       TC90.ATC90M,
       TC90.ATC90N,
       TC90.ATC90O,
       (SELECT AAE013 FROM AC01 WHERE AAC001=TC90.AAC001) AS AAE013,
       TC90_ZZ.BAE011,
       TC90_ZZ.BAE017,
       TC90_ZZ.BAE036,
       TC90_ZZ.BAE019,
       TC90_ZZ.BAE020,
       TC90_ZZ.BAE022,
       TC90.CCC001,
       TC90.ATC90X,
       TC90.ATB903,
       TC90.ATC90P,
       TC90.ATC90Q,
       TC90.ATC90T1,
       TC90.ATC90T2,
       TC90.ATC90T3,
       TC90.ATC90T4,
       TC90.ATC90T5,
       TC90.ATC90T6,
       TC90.ATC90U,
       TC90.ATB910,
       TC90.ATB90R,
       TC90.AAA501,
       TC90.AAA502,
       TC90.ATC90W,
       TC90.ATC9V1,
       TC90.ATB90AB,
       TC90.ATC90AA,
       TC90.ATC90AB,
       TC90.ATC90AC,
       TC90.ATC90AD,
       TC90.ATC90AE,
       TC90.ATC90AF,
       TC90.ATC90AG,
       TC90.ATC90AH,
       TC90.ATC90AI,
       TC90.ATC90AJ,
       TC90.ATC90AK,
       TC90.ATC90AL,
       TC90.ATC90AM,
       TC90.ATC90AN,
       TC90.ATC90AO,
       TC90.ATC90AP,
       TC90.ATC90AQ,
       TC90.ATC90AR,
       (SELECT ATB90AD FROM TB93 WHERE atb930 = tc90.atb930) ATB90AD,
       TC90.ATC90AS,
       TC90.ATC90AT,
       TC90_ZZ.BAE036 AS ATC90AU,
       TC90.ATC90AV,
       TC90.AAE00B,
       TC90.ATC9WC, --新增原因
       TC90.ATC90AW, --是否黑名单
       TC90.AAE002, --费用开始年月
       TC90.AAE003, --费用结束年月
       (select case when count(1)>0 then '有' else '无' end from tc97 where aac001=tc90.aac001 and atc977 = '1') as atc970,
       (select case when count(1)>0 then '有' else '无' end from tc98 where atc970 in (select atc970 from tc97 where aac001=tc90.aac001) and  atc985='1')as atc980,
       TC90_ZZ.ID AS ZZID,
       TC90_ZZ.AAE013 AS ZZAAE013,
       (SELECT ATC97A FROM TC97 WHERE aac001=tc90.aac001 and atc977 = '1' AND ATC970=(SELECT MAX(ATC970)  FROM TC97 WHERE aac001=tc90.aac001 and atc977 = '1')) ATC97A
--alter view V_TC90_ZZ add constraint pk_V_TC90_ZZ_ZZ primary key(ZZID) disable novalidate;
  FROM TC90, AB01,TC90_ZZ
 WHERE TC90.AAB001 = AB01.AAB001 AND TC90.ATC900=TC90_ZZ.ATC900;

CREATE OR REPLACE VIEW V_TC91_TC90 AS
SELECT TC90.ATC900,
       TC90.AAC002,
       TC90.AAC003,
       TC90.AAB004,
       TC90.AAE00A,
       TC90.ATB90AD, --结算方式
       TC91.ATC910,
       TC91.SEQ, -- 扣费序号
       TC91.ATC911, -- 卡号
       TC91.ATC912, --折子原金额
       TC91.ATC916, --  已使用金额
       TC91.ATC913, -- 当前余额
       TC91.ATC914, --   是否国库
       TC91.ATC915, -- 冻结日期
       TC91.BAE011, --冻结经办人代码
       TC91.BAE017, --   冻结经办机构代码
       TC91.BAE036, --冻结经办日期
       TC91.BAE019, --  冻结经办人
       TC91.BAE020, -- 冻结经办机构
       TC91.BAE022, --   冻结机构行政区划
       TC91.AAE013, --    备注
       TC91.AAE100, -- 有效标记
       TC91.AAE011, --   经办人代码
       TC91.AAE017, --    经办机构代码
       TC91.AAE036, -- 经办日期
       TC91.AAE019, --   经办人
       TC91.AAE020, --   经办机构
       TC91.AAE022, -- 机构行政区划
       TC91.ATC917, --    是否优先扣费
       TC90.AAE005--手机号码
--alter view V_TC91_TC90 add constraint pk_V_TC91_TC90 primary key( ATC910) disable novalidate;
  FROM TC91, TC90
 WHERE TC91.ATC900 = TC90.ATC900;


CREATE OR REPLACE VIEW V_TC93_AB01 AS
SELECT NVL(ATC93E,0)+qqje qfje,
       BAZ001,
       BAZ002,
       ATC930,
       ATB900,
       ATC900,
       AAB001,
       AAB004,
       ATB930,
       ATB931,
       ATC931,
       ATC932,
       ATC937,
       AAC001,
       AAC003,
       AAC002,
       AAE005,
       BBB001,
       BBB002,
       ATB90A,
       ATB90Z,
       ATC93X,
       ATC933,
       ATC934,
       ATC935,
       ATC936,
       ATC93K,
       ATC93L,
       ATC93M,
       ATC93Y,
       ATC938,
       ATC939,
       ATC93A,
       ATC93B,
       ATC93H,
       ATC93I,
       ATC93J,
       ATC93Z,
       ATC93AA,
       ATC93AB,
       ATC93D,
       ATC93AC,
       ATC93C,
       ATC93E,
       ATC93G,
       ATC93N,
       ATC93P,
       ATC93R,
       ATC93S,
       ATC93T,
       ATC93U,
       ATC9P2,
       ATC9P3,
       KEYS,
       KEYS_1,
       ATC93V,
       ATC93W,
       AAE114,
       AAE111,
       AAE117,
       AAE136,
       AAE119,
       AAE120,
       AAE122,
       AAE214,
       AAE211,
       AAE217,
       AAE236,
       AAE219,
       AAE220,
       AAE222,
       AAE314,
       AAE311,
       AAE317,
       AAE336,
       AAE319,
       AAE320,
       AAE322,
       ATC910,
       AAE011,
       AAE017,
       AAE036,
       AAE019,
       AAE020,
       AAE022,
       ATC93AD,
       KEYS_2,
       ATC93AE,
       BBA200,
       BAA200,
       BBA300,
       BAA300,
       AAE013,
       AAE002,
       AAE001,
       ATC93AG,
       AAA301,
       AAA302,
       AAA303,
       BBA001,
       BBA002,
       BBA003,
       BBA004,
       BBA005,
       CAA001,
       ATB90T,
       ATC93BA,
       ATC93BB,
       ATC93BC,
       BAA001,
       BAA002,
       BAA003,
       CAA002,
       ATC93BD,
       ATC93BE,
       ATC93BF,
       ATC93BG,
       ATC301,
       ATC302,
       ATC303,
       ATC304,
       ATC305,
       ATC306,
       ATC93Y1,
       ATC93Y2,
       ATC93Y3,
       ATC93YZ,
       ATC93Z1,
       ATC93Z2,
       ATC93Z3,
       AAE00B,
       ATC93Z4,
       ATC93X1,
       ATC93X2,
       ATC93X3,
       ATC93X4,
       ATC93X5,
       ATC93X6,
       AAB004_1,
       ATC908,
       ATC93W1,
       ATC93W2,
       ATC93W3,
       ATC93W4,
       ATC93W5,
       ATC93W6,
       ATC93W7,
       ATC93W8,
       ATC93W9,
       ATC93W10,
       ATC93W11,
       ATC93W12,
       ATC93W13,
       ATC93W14,
       ATC93W15,
       ATC93W16,
       ATC93W17,
       ATC93W18,
       ATC93W19,
       ATC93W20,
       ATC93W21,
       ATC93W22,
       ATC93W23,
       ATC93W24,
       ATC93W25,
       ATC93W26,
       ATC93W27,
       ATC93W28,
       ATC93BH,
       ATC93W29,
       ATC93W30,
       ATC93W31,
       ATC93W32,
       ATC93W33,
       ATC93W34,
       ATC93AR,
       ZZZ011,
       AAA030,
       AAA031,
       QQJE
  FROM (SELECT B.BAZ001,
               B.BAZ002,
               B.ATC930,
               B.ATB900,
               B.ATC900,
               B.AAB001,
               B.AAB004,
               B.ATB930,
               B.ATB931,
               B.ATC931,
               B.ATC932,
               B.ATC937,
               B.AAC001,
               B.AAC003,
               B.AAC002,
               B.AAE005,
               B.BBB001,
               B.BBB002,
               B.ATB90A,
               B.ATB90Z,
               B.ATC93X,
               B.ATC933,
               B.ATC934,
               B.ATC935,
               B.ATC936,
               B.ATC93K,
               B.ATC93L,
               B.ATC93M,
               B.ATC93Y,
               B.ATC938,
               B.ATC939,
               B.ATC93A,
               B.ATC93B,
               B.ATC93H,
               B.ATC93I,
               B.ATC93J,
               B.ATC93Z,
               B.ATC93AA,
               B.ATC93AB,
               B.ATC93D,
               B.ATC93AC,
               B.ATC93C,
               B.ATC93E,
               B.ATC93G,
               B.ATC93N,
               B.ATC93P,
               B.ATC93R,
               B.ATC93S,
               B.ATC93T,
               B.ATC93U,
               B.ATC9P2,
               B.ATC9P3,
               B.KEYS,
               B.KEYS_1,
               B.ATC93V,
               B.ATC93W,
               B.AAE114,
               B.AAE111,
               B.AAE117,
               B.AAE136,
               B.AAE119,
               B.AAE120,
               B.AAE122,
               B.AAE214,
               B.AAE211,
               B.AAE217,
               B.AAE236,
               B.AAE219,
               B.AAE220,
               B.AAE222,
               B.AAE314,
               B.AAE311,
               B.AAE317,
               B.AAE336,
               B.AAE319,
               B.AAE320,
               B.AAE322,
               B.ATC910,
               B.AAE011,
               B.AAE017,
               B.AAE036,
               B.AAE019,
               B.AAE020,
               B.AAE022,
               B.ATC93AD,
               B.KEYS_2,
               B.ATC93AE,
               B.BBA200,
               B.BAA200,
               B.BBA300,
               B.BAA300,
               B.AAE013,
               B.AAE002,
               B.AAE001,
               B.ATC93AG,
               B.AAA301,
               B.AAA302,
               B.AAA303,
               B.BBA001,
               B.BBA002,
               B.BBA003,
               B.BBA004,
               B.BBA005,
               B.CAA001,
               B.ATB90T,
               B.ATC93BA,
               B.ATC93BB,
               B.ATC93BC,
               B.BAA001,
               B.BAA002,
               B.BAA003,
               B.CAA002,
               B.ATC93BD,
               B.ATC93BE,
               B.ATC93BF,
               B.ATC93BG,
               B.ATC301,
               B.ATC302,
               B.ATC303,
               B.ATC304,
               B.ATC305,
               B.ATC306,
               B.ATC93Y1,
               B.ATC93Y2,
               B.ATC93Y3,
               B.ATC93YZ,
               B.ATC93Z1,
               B.ATC93Z2,
               B.ATC93Z3,
               B.AAE00B,
               B.ATC93Z4,
               B.ATC93X1,
               B.ATC93X2,
               B.ATC93X3,
               B.ATC93X4,
               B.ATC93X5,
               B.ATC93X6,
               B.AAB004_1,
               B.ATC908,
               B.ATC93W1,
               B.ATC93W2,
               B.ATC93W3,
               B.ATC93W4,
               B.ATC93W5,
               B.ATC93W6,
               B.ATC93W7,
               B.ATC93W8,
               B.ATC93W9,
               B.ATC93W10,
               B.ATC93W11,
               B.ATC93W12,
               B.ATC93W13,
               B.ATC93W14,
               B.ATC93W15,
               B.ATC93W16,
               B.ATC93W17,
               B.ATC93W18,
               B.ATC93W19,
               B.ATC93W20,
               B.ATC93W21,
               B.ATC93W22,
               B.ATC93W23,
               B.ATC93W24,
               B.ATC93W25,
               B.ATC93W26,
               B.ATC93W27,
               B.ATC93W28,
               B.ATC93BH,
               B.ATC93W29,
               B.ATC93W30,
               B.ATC93W31,
               B.ATC93W32,
               B.ATC93W33,
               B.ATC93W34,
               B.ATC93AR,
               A.BAE011 ZZZ011,
               A.AAA030,
               A.AAA031,
               (SELECT NVL(SUM(NVL(ATB9A1, 0)), 0)
                  FROM TB9A
                 WHERE ATB9A2 = '2'
                   AND DSTATUS = '1'
                   AND UKEY = B.ATC930) QQJE
        --alter view v_tc93_ab01 add constraint pk_v_tc93_ab01 primary key(ATC930) disable novalidate;
          FROM AB01 A, TC93 B

         WHERE A.AAB001 = B.AAB001
         and b.aae214='1');

CREATE OR REPLACE VIEW V_TC93_BALANCE AS
select js.ATB930,
       js.ATC937,
       js.ATC931,
       js.ATC932,
       js.AAE002,
       --alter view v_tc93_balance add constraint pk_v_tc93_balance primary key( ATB930, ATC937, ATC931) disable novalidate;
       t.atb931,
       t.ATB934,
       t.ATB935,
       t.ATB90Y,
       t.ATB90AA,
       (SELECT aab00e FROM Ab01 WHERE aab001 = t.aab001) aab00e
  from tb93 t,
       (SELECT ATB930, ATC937, ATC931, ATC932, AAE002
        FROM TC93
       WHERE AAE001 = AAE002
       GROUP BY ATB930, ATC937, ATC931, ATC932, AAE002) js
 where js.ATB930 = t.ATB930;


-- 380勘(补账·回归): 此前按『依赖 decode 版 V_AC10 族』误摘——dev 四视图全在役且 V_TC93_ZCXJ
-- 真身引 v_tb93_tc93_zcxj(dryrun 实弹 relation does not exist), 换 dev pg_get_viewdef 真身入册。
CREATE OR REPLACE VIEW V_AC10 AS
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
;

-- 380勘(补账·回归): 此前按『依赖 decode 版 V_AC10 族』误摘——dev 四视图全在役且 V_TC93_ZCXJ
-- 真身引 v_tb93_tc93_zcxj(dryrun 实弹 relation does not exist), 换 dev pg_get_viewdef 真身入册。
CREATE OR REPLACE VIEW V_AC10_ZCXJ AS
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
  WHERE aae001 >= 201812::numeric AND atc9t4::text = '3'::text
  GROUP BY atc900, atb930, aae001;
;

-- 380勘(补账·回归): 此前按『依赖 decode 版 V_AC10 族』误摘——dev 四视图全在役且 V_TC93_ZCXJ
-- 真身引 v_tb93_tc93_zcxj(dryrun 实弹 relation does not exist), 换 dev pg_get_viewdef 真身入册。
CREATE OR REPLACE VIEW V_TB93_TC93 AS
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
;

-- 380勘(补账·回归): 此前按『依赖 decode 版 V_AC10 族』误摘——dev 四视图全在役且 V_TC93_ZCXJ
-- 真身引 v_tb93_tc93_zcxj(dryrun 实弹 relation does not exist), 换 dev pg_get_viewdef 真身入册。
CREATE OR REPLACE VIEW V_TB93_TC93_ZCXJ AS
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
          WHERE tc90.atc900 = tc93.atc900) AS atc904
   FROM tc93
     LEFT JOIN v_ac10_zcxj ac10 ON tc93.atc900 = ac10.atc900 AND tc93.atc937::text = '1'::text AND tc93.aae001 = ac10.aae001 AND tc93.atb930 = ac10.atb930
  WHERE tc93.aae002 > '201812'::numeric
  ORDER BY (( SELECT tc90.atc904
           FROM tc90
          WHERE tc90.atc900 = tc93.atc900)), tc93.atc930;
;

-- 380勘(补账): 原段 Oracle 残留语法(dryrun 实弹), 整体换 dev pg_get_viewdef 真身。
CREATE OR REPLACE VIEW V_TC93_ZCXJ AS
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
;

CREATE OR REPLACE VIEW V_TC97_DA AS
SELECT B.AAC003,
       B.AAC002,
       B.AAB004_1 AS MC,
       A.ATC97E,
       A.ATC97F,
       A.BAZ001,
       A.BAZ002,
       A.ATC970,
       A.ID,
       A.AAC001,
       A.ATC971,
       A.ATC972,
       A.ATC975,
       A.ATC976,
       A.ATC97C,
       A.ATC977,
       A.AAE011,
       A.AAE017,
       A.AAE036,
       A.AAE019,
       A.AAE020,
       A.AAE022,
       A.BAE011,
       A.BAE017,
       A.BAE036,
       A.BAE019,
       A.BAE020,
       A.BAE022,
       A.AAE013,
       A.AAA001,
       A.AAA004,
       A.ATC978,
       A.ATC979,
       A.ATC97B,
       A.AAE113,
       A.ATC97A,
       A.AAE111,
       A.AAE117,
       A.AAE136,
       A.AAE119,
       A.AAE120,
       A.AAE122,
       A.ATC97D,
       (select count(1) from tc98 where atc970=A.atc970) as atc980,
       B.Aab004,
       B.ATB90R
  FROM TC97 A, TC90 B
 WHERE A.ATC97B = '1'
   AND A.ATC977 = '1'
      --alter view v_tc97_da add constraint pk_v_tc97_da primary key (atc970) DISABLE NOVALIDATE
   AND A.ID = B.ATC900
UNION ALL
SELECT B.AAC003,
       B.AAC002,
       B.AAC180 AS MC,
       A.ATC97E,
       A.ATC97F,
       A.BAZ001,
       A.BAZ002,
       A.ATC970,
       A.ID,
       A.AAC001,
       A.ATC971,
       A.ATC972,
       A.ATC975,
       A.ATC976,
       A.ATC97C,
       A.ATC977,
       A.AAE011,
       A.AAE017,
       A.AAE036,
       A.AAE019,
       A.AAE020,
       A.AAE022,
       A.BAE011,
       A.BAE017,
       A.BAE036,
       A.BAE019,
       A.BAE020,
       A.BAE022,
       A.AAE013,
       A.AAA001,
       A.AAA004,
       A.ATC978,
       A.ATC979,
       A.ATC97B,
       A.AAE113,
       A.ATC97A,
       A.AAE111,
       A.AAE117,
       A.AAE136,
       A.AAE119,
       A.AAE120,
       A.AAE122,
       A.ATC97D,
       (select count(1) from tc98 where atc970=A.atc970) as atc980,
       '',
       ''
  FROM TC97 A, TC9F B
 WHERE A.ATC97B = '2'
   AND A.ATC977 = '1'
   AND A.ID = B.ATC9F0
UNION ALL

SELECT A.AAC003,
       A.AAC002,
       A.AAB004 AS MC,
       A.ATC97E,
       A.ATC97F,
       A.BAZ001,
       A.BAZ002,
       A.ATC970,
       A.ID,
       A.AAC001,
       A.ATC971,
       A.ATC972,
       A.ATC975,
       A.ATC976,
       A.ATC97C,
       A.ATC977,
       A.AAE011,
       A.AAE017,
       A.AAE036,
       A.AAE019,
       A.AAE020,
       A.AAE022,
       A.BAE011,
       A.BAE017,
       A.BAE036,
       A.BAE019,
       A.BAE020,
       A.BAE022,
       A.AAE013,
       A.AAA001,
       A.AAA004,
       A.ATC978,
       A.ATC979,
       A.ATC97B,
       A.AAE113,
       A.ATC97A,
       A.AAE111,
       A.AAE117,
       A.AAE136,
       A.AAE119,
       A.AAE120,
       A.AAE122,
       A.ATC97D,
              (select count(1) from tc98 where atc970=A.atc970) as atc980,
       '',
       ''
  FROM TC97 A
 WHERE A.ATC97B = '3'
   AND A.ATC977 = '1';

CREATE OR REPLACE VIEW V_TC97_DSH AS
select '1' as type, b.aac003, b.aac002, b.aab004 as mc, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
  from tc97 a, tc90 b
 where a.atc97b = '1'
   and a.atc97a = '0'
   --alter view v_tc97_dsh add constraint pk_v_tc97_dsh primary key (atc970) DISABLE NOVALIDATE
   and a.atc977 is null
   and a.id = b.atc900
union all
select '1' as type, b.aac003, b.aac002, b.AAC180 as mc, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
  from tc97 a, tc9f b
 where a.atc97b = '2'
   and a.atc97a = '0'
   and a.id = b.ATC9F0
   and a.atc977 is null
union all
select '1' as type,a.aac003,a.aac002,a.aab004, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
  from tc97 a
 where a.atc97b = '3'
   and a.atc97a = '0'
   and a.atc977 is null
union all

 (select '2' as type, b.aac003, b.aac002, b.aab004 as mc, a.ATC97E,a.ATC97F, a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
    from tc97 a, tc90 b
   where a.atc97b = '1'
     and a.atc97a = '1'
     and a.id = b.atc900
     and exists (select 1
            from tc9h
           where tc9h.atc97a = '0'
             and tc9h.atc970 = a.atc970)
  union all
  select '2' as type, b.aac003, b.aac002, b.AAC180 as mc, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
    from tc97 a, tc9f b
   where a.atc97b = '2'
     and a.atc97a = '1'
     and a.id = b.ATC9F0
     and exists (select 1
            from tc9h
           where tc9h.atc97a = '0'
             and tc9h.atc970 = a.atc970))
             union all

 (select '3' as type, b.aac003, b.aac002, b.aab004 as mc, a.ATC97E,a.ATC97F, a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
    from tc97 a, tc90 b
   where a.atc97b = '1'
     and a.atc97a = '1'
     and a.id = b.atc900
     and exists (select 1
            from tc9g
           where tc9g.atc97a = '0'
             and tc9g.atc970 = a.atc970)
  union all
  select '3' as type, b.aac003, b.aac002, b.AAC180 as mc, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
    from tc97 a, tc9f b
   where a.atc97b = '2'
     and a.atc97a = '1'
     and a.id = b.ATC9F0
     and exists (select 1
            from tc9g
           where tc9g.atc97a = '0'
             and tc9g.atc970 = a.atc970))
  union all
(select '4' as type, b.aac003, b.aac002, b.aab004 as mc, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
  from tc97 a, tc90 b
 where a.atc97b = '1'
   and a.atc97a = '0'
   and a.atc977 = '1'
   --alter view v_tc97_dsh add constraint pk_v_tc97_dsh primary key (atc970) DISABLE NOVALIDATE
   and a.id = b.atc900
union all
select '4' as type, b.aac003, b.aac002, b.AAC180 as mc, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
  from tc97 a, tc9f b
 where a.atc97b = '2'
   and a.atc97a = '0'
   and a.atc977 = '1'
   and a.id = b.ATC9F0
union all
select '4' as type,a.aac003,a.aac002,a.aab004, a.ATC97E,a.ATC97F,a.BAZ001,a.BAZ002,a.ATC970,a.ID,a.AAC001,a.ATC971,a.ATC972,a.ATC975,a.ATC976,a.ATC97C,a.ATC977,a.AAE011,a.AAE017,a.AAE036,a.AAE019,a.AAE020,a.AAE022,a.BAE011,a.BAE017,a.BAE036,a.BAE019,a.BAE020,a.BAE022,a.AAE013,a.AAA001,a.AAA004,a.ATC978,a.ATC979,a.ATC97B,a.AAE113,a.ATC97A,a.AAE111,a.AAE117,a.AAE136,a.AAE119,a.AAE120,a.AAE122,a.ATC97D
  from tc97 a
 where a.atc97b = '3'
   and a.atc97a = '0'
   and a.atc977 = '1');

CREATE OR REPLACE VIEW V_TC98_AC01 AS
SELECT TC98.BAZ001,TC98.BAZ002,TC98.ATC980,TC98.ATC970,TC98.ATC981,TC98.ATC982,TC98.ATC983,TC98.ATC984,TC98.ATC985,TC98.AAE011,TC98.AAE017,TC98.AAE036,TC98.AAE019,TC98.AAE020,TC98.AAE022,TC98.BAE011,TC98.BAE017,TC98.BAE036,TC98.BAE019,TC98.BAE020,TC98.BAE022,TC98.AAE013,TC98.ATC986,TC98.ATC987,TC98.AAC001,AC01.AAC002,AC01.AAC003 FROM
TC98,AC01 where TC98.AAC001=AC01.AAC001;

-- 380勘(补账): 原段 Oracle 残留语法(dryrun 实弹), 整体换 dev pg_get_viewdef 真身。
CREATE OR REPLACE VIEW V_TC9A AS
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
;


CREATE OR REPLACE VIEW V_TC9Q_GS AS
SELECT (SELECT SUM(ATC9QW)
          FROM TC9Q_GS A
         WHERE A.ATC9QY = '1'
           AND A.ATC9Q0 = T.ATC9Q0) DZF,
       T.ATC9Q0,
       --alter view V_TC9Q_GS add constraint pk_V_TC9Q_GS primary key (ATC9Q0) DISABLE NOVALIDATE
       T.ATC900,
       T.AAC001,
       T.AAC003,
       T.AAC002,
       T.ATB900,
       T.ATB930,
       T.ATB931,
       T.ATB903,
       T.AAB001,
       T.AAB004,
       T.ATC9Q1,
       T.ATC9Q2,
       T.ATC9Q3,
       T.BBB001,
       T.BBB002,
       T.ATC9Q4,
       T.ATC9Q5,
       T.ATC9Q6,
       T.ATC9Q7,
       T.ATC9Q8,
       T.ATC9Q9,
       T.ATC9QA,
       T.ATC9QB,
       T.ATC9QC,
       T.ATC9QD,
       T.ATC9QE,
       T.AAE011,
       T.AAE017,
       T.AAE036,
       T.AAE019,
       T.AAE020,
       T.AAE022,
       T.AAEA11,
       T.AAEA36,
       T.AAEB11,
       T.AAEB36,
       T.AAEC11,
       T.AAEC36,
       T.AAED11,
       T.AAED36,
       T.AAEE11,
       T.AAEE36,
       T.AAC004,
       T.ATC9QF,
       T.ATC9QG,
       T.ATC9QH,
       T.ATC9QI,
       T.ATC9QJ,
       T.ATC9QK,
       T.ATC9QL,
       T.ATC9QM,
       T.ATC9QN,
       T.ATC9QP,
       T.ATC9QQ,
       T.ATC9QR,
       T.ATC9QS,
       T.ATC9QT,
       T.ATC9QU,
       T.AAA031,
       T.ATC9QV,
       T.ATC9QW,
       T.ATC9QX,
       T.ATC9QY,
       T.ATC9QZB,
       T.ATC9QZA,
       T.ATC9QZC,
       T.ATC9QZD,
       T.ATC9QZF,
       T.ATC9QSH,
       T.ATC9QSH2,
       T.AAB00E
  FROM TC9Q T
 WHERE T.ATC9Q1 = '2';

CREATE OR REPLACE VIEW V_TC9V AS
SELECT AAC001 || '|' || ATC9E0 KEY,
       AAC001,
       AAC002,
       AAC003,
       ATC9V1,
       ATC9U1,
       MIN(ATC9V3) AAE002_BEGIN,
       MAX(ATC9V3) AAE002_END,
       MAX(ATC9U2) ATC9U2,
       SUM(nvl(ATC9U5,0)) ATC9U5,
       SUM(nvl(ATC9V5,0)) ATC9V5,
       SUM(NVL(ATC9VA,0)) ATC9VA,
       SUM(NVL(ATC9VB,0)) ATC9VB,
       ATC9E0,
       ATC9VC,
       ATC9V2
--alter view V_TC9V add constraint pk_V_TC9V primary key(KEY) disable novalidate;
  FROM TC9V
 WHERE ATC9V6 = '3'
   AND ATC9V7 = '1'
   AND ATC9TE = '1'
 GROUP BY AAC001, AAC002, AAC003, ATC9V1, ATC9U1, ATC9E0, ATC9VC, ATC9V2;

CREATE OR REPLACE VIEW V_TC9W1_AB01 AS
SELECT A.BAZ001,
       A.BAZ002,
       A.ATC9W0,
       A.AAE002,
       A.ATC900,
       A.AAA100,
       A.AAA101,
       A.AAC001,
       A.ATB900,
       A.AAB001,
       A.AAB004,
       A.ATB90X,
       A.ATC9W1,
       A.AAA030,
       A.AAA031,
       A.ABP001,
       A.AAC002,
       A.AAC003,
       A.ABP004,
       A.ABP005,
       A.ABP006,
       A.ABP007,
       A.ABP008,
       A.ABP009,
       A.ABP00A,
       A.ABP00B,
       A.ABP00C,
       A.ABP00D,
       A.ABP00E,
       A.ABP00F,
       A.ABP00G,
       A.ABP00H,
       A.ABP00I,
       A.ABP00J,
       A.ABP00K,
       A.ATC9W8,
       A.ATC9W2,
       A.AAE013,
       A.AAE011,
       A.AAE017,
       A.AAE036,
       A.AAE019,
       A.AAE020,
       A.AAE022,
       A.AAA005,
       A.ABP014,
       A.ABP015,
       A.AAA90Y,
       A.ATC904,
       A.AAA302_1,
       A.AAA302_2,
       A.ATC93BD,
       A.AAE003,
       A.ABPZZZ,
       A.ATC9W0_1,
       A.ABP016,
       A.ZYNUM,
       A.JYNUM,
       A.ABP017,
       B.BAE011 ZZZ011
       --alter view v_tc9w1_ab01 add constraint pk_v_tc9w1_ab01 primary key(ATC9W0) disable novalidate;
  FROM TC9W1 A, AB01 B
 WHERE A.AAB001 = B.AAB001;

CREATE OR REPLACE VIEW V_TD04_TB93 AS
SELECT A.ATB930,A.AAE002,A.CNT,A.ATD043,A.ATB90A,A.ATD047, B.ATB931
--alter view v_td04_tb93 add constraint pk_v_td04_tb93 primary key (ATB930, AAE002) DISABLE NOVALIDATE
  FROM (SELECT ATB930,
               AAE002,
               COUNT(*) CNT,
               cast(SUM(ATD043) as NUMERIC(12,2)) ATD043,
               cast(SUM(ATB90A) as NUMERIC(12,2)) ATB90A,
               cast(SUM(ATD047) as NUMERIC(12,2)) ATD047
          FROM TD04
         WHERE AAE114 = '1'
         GROUP BY ATB930, AAE002) A,
       TB93 B
 WHERE A.ATB930 = B.ATB930;



-- 380勘: 同 V6 三坏视图段摘除 (3 段·dev 现役无此视图=当年即建不成, 与 dev 同形摘除)

-- 380勘: V_AB01(CONNECT BY 残骸)+V_AC10/V_AC10_ZCXJ/V_TC90_HTBA/V_TC9F(decode 依赖·PG 无此函数) 五视图段摘除——dev 最终形=V11__views_fix_gap 修正版(RECURSIVE/无 decode)实证覆盖, 与 dev 服役路径同形。
-- 380勘: V_TB93_AB07/V_TC8T_TC8V/V_TC90_TC97 三视图段摘除(Oracle (+) 外连接旧语法残骸)——dev 最终形=V11 修正版覆盖。

-- 380勘: 八视图段摘除(Oracle 残骸 rownum/PKG_COMMON 等, dev 最终形=V11 修正版覆盖)。
-- 380勘: V_ZDGZFFQD 坏段(rownum/PKG_COMMON 残骸)摘除, 按 dev 现役定义补回(dev 手工修正版
-- 当年未落迁移件·pg_get_viewdef 导出, 380 补账):
CREATE OR REPLACE VIEW V_ZDGZFFQD AS
SELECT t.atc930,
    a.zzh AS xmh,
    b.aae00a,
    b.aac003,
    a.money AS atc93c,
    t.atb931,
    t.aab004,
    t.atc931,
    t.atc932,
    ''::text AS rybdqk,
    ''::text AS aae013,
    t.atc937
   FROM tc93 t,
    tc90 b,
    ( SELECT t_1.atc930,
            a_1.atc911 AS zzh,
            t_1.money
           FROM tc91 a_1,
            tc91_log t_1
          WHERE t_1.atc910 = a_1.atc910) a
  WHERE t.atc900 = b.atc900 AND a.atc930 = t.atc930 AND (EXISTS ( SELECT 1
           FROM tc91_log a_1
          WHERE t.atc930 = a_1.atc930));

-- 380勘: V_TB93_TC93/V_TB93_TC93_ZCXJ/V_TC93_AAE005 摘除(引用 decode 版 V_AC10 族)——dev 最终形=V11 修正版。
-- 380勘: V_TC90_TC90LIST/V_TJ02 坏段摘除, 按 dev 现役定义补回(修正当年未落件·pg_get_viewdef 导出):
CREATE OR REPLACE VIEW V_TC90_TC90LIST AS
SELECT a.bae011 AS zzz011,
    b.baz001,
    b.baz002,
    b.atc900 AS ikey,
    b.atc900,
    b.atb930,
    b.atb900,
    b.aab001,
    b.id,
    b.aab004,
    b.aab001_1,
    b.id_1,
    b.aab004_1,
    b.aac001,
    b.aac003,
    b.aac002,
    b.aac004,
    b.aac006,
    b.atc901,
    b.aab299,
    b.bab305,
    b.aac017,
    b.aac011,
    b.aac024,
    b.aae006,
    b.aac009,
    b.aac005,
    b.aac033,
    b.aae005,
    b.aac181,
    b.aac180,
    b.aac182,
    b.aac183,
    b.aac007,
    b.aac015,
    b.aac184,
    b.aca111,
    b.aca112,
    b.aac014,
    b.bac014,
    b.aac185,
    b.aac025,
    b.aae008,
    b.aae00d,
    b.atc902,
    b.atc90r,
    b.aae009,
    b.aae00a,
    b.aac013,
    b.aae00p,
    b.atc903,
    b.atc904,
    b.atc905,
    b.atc907,
    b.atc908,
    b.atc909,
    b.atc90a,
    b.atc90b,
    b.atc90c,
    b.atc90d,
    b.atc90e,
    b.atb904,
    b.atc90f,
    b.atc90g,
    b.atc90h,
    b.aaa001,
    b.aaa002,
    b.aaa003,
    b.aaa004,
    b.aaa100,
    b.aaa101,
    b.aaa201,
    b.aaa202,
    b.aaa301,
    b.aaa302,
    b.aaa303,
    b.aaa304,
    b.aaa305,
    b.aaa306,
    b.atb90s,
    b.aaa401,
    b.aaa402,
    b.aaa403,
    b.aaa404,
    b.aaa405,
    b.aaa406,
    b.aaa407,
    b.bbb001,
    b.bbb002,
    b.aae100,
    b.aae011,
    b.aae017,
    b.aae036,
    b.aae019,
    b.aae020,
    b.aae022,
    b.atc90i,
    b.atc90j,
    b.atc90k,
    b.atc90l,
    b.atc90m,
    b.atc90n,
    b.atc90o,
    b.aae013,
    b.bae011,
    b.bae017,
    b.bae036,
    b.bae019,
    b.bae020,
    b.bae022,
    b.ccc001,
    b.atc90x,
    b.atb903,
    b.atc90p,
    b.atc90q,
    b.atc90t1,
    b.atc90t2,
    b.atc90t3,
    b.atc90t4,
    b.atc90t5,
    b.atc90t6,
    b.atc90u,
    b.atb910,
    b.atb90r,
    b.aaa501,
    b.aaa502,
    b.atc90w,
    b.atc9v1,
    b.atb90ab,
    b.atc90aa,
    b.atc90ab,
    b.atc90ac,
    b.atc90ad,
    b.atc90ae,
    b.atc90af,
    b.atc90ag,
    b.atc90ah,
    b.atc90ai,
    b.atc90aj,
    b.atc90ak,
    b.atc90al,
    b.atc90am,
    b.atc90an,
    b.atc90ao,
    b.atc90ap,
    b.atc90aq,
    b.atc90ar,
    b.atb90ad,
    b.atc90as,
    b.atc90at,
    b.atc90au,
    b.atc90av,
    b.aae00b,
    b.atc9wc,
    b.atc90aw,
    b.aae002,
    b.aae003,
    b.aac012,
    b.atb90ra,
    b.aaa701,
    b.aaa702,
    b.atc90pa,
    b.aaa601,
    b.aaa602,
    b.aaa005,
    b.aaa110,
    b.aaa111,
    b.aaa120,
    b.aaa121,
    b.aaa308,
    b.atc90ax,
    b.atb90c,
    b.atb90a,
    b.atb90b,
    b.aaa408,
    b.aaa801,
    b.atc90za,
    b.atc90zb,
    b.aaa803,
    b.aaa203,
    b.aaa204,
    b.aaa503,
    b.aaa504,
    b.aaa603,
    b.aaa604,
    b.aac008,
    b.aaa605,
    b.aaa208,
    b.aaa508,
    b.aaa608,
    b.aaa209,
    b.aaa509,
    b.aaa609,
    b.zynum,
    b.jynum
   FROM ab01 a,
    tc90 b
  WHERE a.aab001 = b.aab001;
CREATE OR REPLACE VIEW V_TJ02 AS
SELECT atc930,
    atb930,
    atb931,
    atc931,
    atc932,
    aac001,
    aac003,
    aac002,
    atc933,
    atc937,
    atj021,
    atj022,
    aaa301,
    baa001,
    bba001,
    baa003,
    bba003,
    baa002,
    bba002,
    bba005,
    bba004,
    aaa303,
    caa002,
    caa001,
    atj023,
    atj024,
    atj025,
    atj026,
    atj027,
    atc93s,
    atb90z,
    atj028,
    atj029,
    aab004,
    atb90k,
    atb90l,
    atb90m,
    atb90n,
    atb90o,
    atb90s,
    atb90k_,
    atb90l_,
    atb90m_,
    atb90s_,
    atj02a,
    atj02b,
    atj02c,
    atj02d,
    islock,
    atj02e,
    aae011,
    aae017,
    aae036,
    aae019,
    aae020,
    aae022,
    aae211,
    aae217,
    aae236,
    aae219,
    aae220,
    aae222,
    aae002,
    bba000,
    baa000,
    bba100,
    baa100,
    caa101,
    caa102,
    atc9p5,
    type,
    aae00a,
    aae013,
    tj02lb,
    ( SELECT ab01.aab00e
           FROM ab01
          WHERE ab01.aab001 = (( SELECT tb93.aab001
                   FROM tb93
                  WHERE tb93.atb930 = tj02.atb930))) AS aab00e
   FROM tj02
  WHERE atc930 = '0'::numeric;

-- 380勘: V_TB96/V_TC90_TB91/V_TC93_TC9AA 摘除(单参 TO_CHAR(numeric)=V8 函数在 V6b 后才建·时序倒挂)——按 dev 现役定义补回(修正当年未落件):
CREATE OR REPLACE VIEW V_TB96 AS
SELECT zzz011,
    baz001,
    baz002,
    atb960,
    atb930,
    atb931,
    aab001,
    aab004,
    aaa030,
    aaa031,
    atc937,
    aae002,
    atb961,
    atb962,
    atb963,
    atb964,
    atb965,
    atb96z,
    aae013,
    aae011,
    aae017,
    aae036,
    aae019,
    aae020,
    aae022,
    atb96y,
    atb96x,
    to_char(gzze) AS gzze,
    to_char(bxze_gz) AS bxze_gz,
    to_char(glf_gz) AS glf_gz,
    to_char(bx_shebao) AS bx_shebao,
    to_char(bx_shengyibao) AS bx_shengyibao,
    to_char(bx_shiyibao) AS bx_shiyibao,
    to_char(bx_shenggs) AS bx_shenggs,
    to_char(bx_shigs) AS bx_shigs,
    to_char(bx_shenggjj) AS bx_shenggjj,
    to_char(bx_shigjj) AS bx_shigjj,
    to_char(bx_shengyibao + bx_shiyibao) AS bx_yb,
    to_char(bx_shenggs + bx_shigs) AS bx_gs,
    to_char(bx_shenggjj + bx_shigjj) AS bx_gjj,
    to_char(bx_shebao + bx_shengyibao + bx_shiyibao + bx_shenggs + bx_shigs + bx_shenggjj + bx_shigjj) AS bx_zj
   FROM ( SELECT a.bae011 AS zzz011,
            b.baz001,
            b.baz002,
            b.atb960,
            b.atb930,
            b.atb931,
            b.aab001,
            b.aab004,
            b.aaa030,
            b.aaa031,
            b.atc937,
            b.aae002,
            b.atb961,
            b.atb962,
            b.atb963,
            b.atb964,
            b.atb965,
            b.atb96z,
            b.aae013,
            b.aae011,
            b.aae017,
            b.aae036,
            b.aae019,
            b.aae020,
            b.aae022,
            b.atb96y,
            b.atb96x,
            ( SELECT nvl(sum(tc93.atc93aa), 0::numeric) + nvl(sum(tc93.atc93x1), 0::numeric) + nvl(sum(tc93.atc93x5), 0::numeric) + nvl(sum(tc93.atc93y1), 0::numeric) + nvl(sum(tc93.atc93k), 0::numeric) + nvl(sum(tc93.atc93m), 0::numeric) + nvl(sum(tc93.atc93w34), 0::numeric)
                   FROM tc93
                  WHERE tc93.atc937::text = b.atc937::text AND tc93.atc931 = b.aae002 AND tc93.atb930 = b.atb930) AS gzze,
            (( SELECT nvl(sum(tc93.bba200), 0::numeric) + nvl(sum(tc93.atc93bc), 0::numeric) + nvl(sum(tc93.atc93ba), 0::numeric)
                   FROM tc93
                  WHERE tc93.atc937::text = b.atc937::text AND tc93.atc931 = b.aae002 AND tc93.atb930 = b.atb930)) + (( SELECT nvl(sum(z.baa200), 0::numeric) + nvl(sum(z.atc93be), 0::numeric)
                   FROM tc90 x,
                    tc93 z
                  WHERE x.atc900 = z.atc900 AND x.aae00p::text = '5'::text AND z.atc937::text = b.atc937::text AND z.atc931 = b.aae002 AND z.atb930 = b.atb930)) AS bxze_gz,
            ( SELECT nvl(sum(tc93.atb90a), 0::numeric) AS nvl
                   FROM tc93
                  WHERE tc93.atc937::text = b.atc937::text AND tc93.atc931 = b.aae002 AND tc93.atb930 = b.atb930) AS glf_gz,
            ( SELECT nvl(sum(tj0a.atj0a7_z), 0::numeric) AS nvl
                   FROM tj0a
                  WHERE tj0a.aae002 = b.aae002 AND tj0a.atb930 = b.atb930) AS bx_shebao,
            ( SELECT nvl(sum(tj0b.atj0b5), 0::numeric) AS nvl
                   FROM tj0b
                  WHERE tj0b.aae002 = b.aae002 AND tj0b.atb930 = b.atb930) AS bx_shengyibao,
            ( SELECT nvl(sum(tj0c.atj0c5), 0::numeric) AS nvl
                   FROM tj0c
                  WHERE tj0c.aae002 = b.aae002 AND tj0c.atb930 = b.atb930) AS bx_shiyibao,
            ( SELECT nvl(sum(tj0f.atj0f5), 0::numeric) AS nvl
                   FROM tj0f
                  WHERE tj0f.aae002 = b.aae002 AND tj0f.atb930 = b.atb930) AS bx_shenggs,
            ( SELECT nvl(sum(tj0g.atj0c5), 0::numeric) AS nvl
                   FROM tj0g
                  WHERE tj0g.aae002 = b.aae002 AND tj0g.atb930 = b.atb930) AS bx_shigs,
            ( SELECT nvl(sum(tj0d.atj0d5), 0::numeric) AS nvl
                   FROM tj0d
                  WHERE tj0d.aae002 = b.aae002 AND tj0d.atb930 = b.atb930) AS bx_shenggjj,
            ( SELECT nvl(sum(tj0e.atj0e5), 0::numeric) AS nvl
                   FROM tj0e
                  WHERE tj0e.aae002 = b.aae002 AND tj0e.atb930 = b.atb930) AS bx_shigjj
           FROM ab01 a,
            tb96 b
          WHERE a.aab001 = b.aab001) t;
CREATE OR REPLACE VIEW V_TC90_TB91 AS
SELECT tc90.atc900,
    tc90.aac002,
    tc90.aac003,
    tc90.aae00a,
    tc90.aac012,
    tc90.atc90l,
    tb91.baz001,
    tb91.baz002,
    tb91.atb910,
    tb91.atb91z,
    tb91.atb911,
    tb91.atb912,
    tb91.atb913,
    tb91.aae011,
    tb91.aae017,
    tb91.aae036,
    tb91.aae019,
    tb91.aae020,
    tb91.aae022,
    tb91.bae011,
    tb91.bae017,
    tb91.bae036,
    tb91.bae019,
    tb91.bae020,
    tb91.bae022,
    tb91.aae013,
    tb91.atb900,
    tb91.aab00e,
    tb91.aab004,
    tb91.atb931,
    tc90.aac004,
    tc90.atc904,
    tc90.aaa301 AS atc9w2,
    tc90.atc9wc,
    tc90.atc909,
    tc90.aac009,
    tc90.atc902,
    tc90.aae008,
    tc90.aae005,
    tc90.aae00d,
    tc90.atc90g,
    j_aaa030.aaa030,
    j_aaa031.aaa031,
    tc90.atc908,
    tc90.atc90c,
    tc90.atc90d,
    tc90.aaa201,
    tc90.aaa100,
    tc90.aaa101,
    to_char(tc90.atc905) AS atc905,
    to_char(tc90.aaa301) AS aaa301,
    tc90.aaa501,
    tc90.aaa120,
    tc90.aaa121,
    tc90.atb90s,
    to_char(tc90.aaa303) AS aaa303,
    tc90.aaa601,
    tc90.aaa110,
    tc90.aaa111,
    tc90.zynum,
    tc90.jynum,
    to_char(tc90.aaa302) AS aaa302
   FROM tc90
     LEFT JOIN ab01 j_aaa030 ON j_aaa030.aab001 = tc90.aab001
     LEFT JOIN ab01 j_aaa031 ON j_aaa031.aab001 = tc90.aab001,
    tb91
  WHERE (tb91.atb911::text = ANY (ARRAY['20'::character varying::text, '23'::character varying::text, '27'::character varying::text])) AND tb91.atb91z = tc90.atc900 AND tb91.bae_void::text = '0'::text
UNION ALL
 SELECT tc90.atc900,
    tc90.aac002,
    tc90.aac003,
    tc90.aae00a,
    tc90.aac012,
    tc90.atc90l,
    tb91.baz001,
    tb91.baz002,
    tb91.atb910,
    tb91.atb91z,
    tb91.atb911,
    tb91.atb912,
    tb91.atb913,
    tb91.aae011,
    tb91.aae017,
    tb91.aae036,
    tb91.aae019,
    tb91.aae020,
    tb91.aae022,
    tb91.bae011,
    tb91.bae017,
    tb91.bae036,
    tb91.bae019,
    tb91.bae020,
    tb91.bae022,
    tb91.aae013,
    tb91.atb900,
    tb91.aab00e,
    tb91.aab004,
    tb91.atb931,
    NULL::character varying AS aac004,
    NULL::numeric AS atc904,
    NULL::numeric AS atc9w2,
    NULL::character varying AS atc9wc,
    NULL::character varying AS atc909,
    NULL::character varying AS aac009,
    NULL::character varying AS atc902,
    NULL::numeric AS aae008,
    NULL::character varying AS aae005,
    NULL::character varying AS aae00d,
    NULL::character varying AS atc90g,
    j_aaa030.aaa030,
    j_aaa031.aaa031,
    tc90.atc908,
    tc90.atc90c,
    tc90.atc90d,
    tc90.aaa201,
    tc90.aaa100,
    tc90.aaa101,
    to_char(tc90.atc905) AS atc905,
    to_char(tc90.aaa301) AS aaa301,
    tc90.aaa501,
    tc90.aaa120,
    tc90.aaa121,
    tc90.atb90s,
    to_char(tc90.aaa303) AS aaa303,
    tc90.aaa601,
    tc90.aaa110,
    tc90.aaa111,
    tc90.zynum,
    tc90.jynum,
    to_char(tc90.aaa302) AS aaa302
   FROM tc90
     LEFT JOIN ab01 j_aaa030 ON j_aaa030.aab001 = tc90.aab001
     LEFT JOIN ab01 j_aaa031 ON j_aaa031.aab001 = tc90.aab001,
    tb91,
    tc92
  WHERE (tb91.atb911::text = ANY (ARRAY['21'::character varying::text, '25'::character varying::text])) AND tc92.atc920 = tb91.atb91z AND tc92.atc900 = tc90.atc900 AND tb91.bae_void::text = '0'::text
UNION ALL
 SELECT NULL::numeric AS atc900,
    NULL::character varying AS aac002,
    NULL::character varying AS aac003,
    NULL::character varying AS aae00a,
    NULL::character varying AS aac012,
    NULL::character varying AS atc90l,
    tb91.baz001,
    tb91.baz002,
    tb91.atb910,
    tb91.atb91z,
    tb91.atb911,
    tb91.atb912,
    tb91.atb913,
    tb91.aae011,
    tb91.aae017,
    tb91.aae036,
    tb91.aae019,
    tb91.aae020,
    tb91.aae022,
    tb91.bae011,
    tb91.bae017,
    tb91.bae036,
    tb91.bae019,
    tb91.bae020,
    tb91.bae022,
    tb91.aae013,
    tb91.atb900,
    tb91.aab00e,
    tb91.aab004,
    tb91.atb931,
    NULL::character varying AS aac004,
    NULL::numeric AS atc904,
    NULL::numeric AS atc9w2,
    NULL::character varying AS atc9wc,
    NULL::character varying AS atc909,
    NULL::character varying AS aac009,
    NULL::character varying AS atc902,
    NULL::numeric AS aae008,
    NULL::character varying AS aae005,
    NULL::character varying AS aae00d,
    NULL::character varying AS atc90g,
    NULL::numeric AS aaa030,
    NULL::character varying AS aaa031,
    NULL::character varying AS atc908,
    NULL::date AS atc90c,
    NULL::date AS atc90d,
    NULL::numeric AS aaa201,
    NULL::character varying AS aaa100,
    NULL::character varying AS aaa101,
    ''::text AS atc905,
    ''::text AS aaa301,
    NULL::numeric AS aaa501,
    NULL::character varying AS aaa120,
    NULL::character varying AS aaa121,
    NULL::character varying AS atb90s,
    ''::text AS aaa303,
    NULL::numeric AS aaa601,
    NULL::character varying AS aaa110,
    NULL::character varying AS aaa111,
    NULL::character varying AS zynum,
    NULL::character varying AS jynum,
    ''::text AS aaa302
   FROM tb91
  WHERE tb91.atb911::text = '26'::text AND tb91.bae_void::text = '0'::text;
CREATE OR REPLACE VIEW V_TC93_TC9AA AS
SELECT aae002,
    atc937,
    aab004,
    aac003,
    aac002,
    to_char(atc93aa) AS atc93aa,
    to_char(atc93c) AS atc93c,
    to_char(caa002) AS caa002,
    to_char(atc9aab) AS atc9aab,
    atc93w4,
    atc93w21,
    atc93w33,
    lx
   FROM ( SELECT to_number(tc9aa.atc9aa2::text) AS aae002,
            '1'::character varying AS atc937,
            tc9aa.aab004,
            tc9aa.aac003,
            tc9aa.aac002,
            to_number(tc9aa.atc9aa4::text) AS atc93aa,
            to_number(tc9aa.atc9aa6::text) AS atc93c,
            0 AS caa002,
            to_number(tc9aa.atc9aab::text) AS atc9aab,
            0 AS atc93w4,
            0 AS atc93w21,
            0 AS atc93w33,
            '历史工资'::text AS lx
           FROM tc9aa
        UNION
         SELECT tc93.aae002,
            tc93.atc937,
            tc93.aab004,
            tc93.aac003,
            tc93.aac002,
            tc93.atc93aa,
            tc93.atc93c,
            tc93.caa002,
            tc93.atc93k AS atc9aab,
            tc93.atc93w4,
            tc93.atc93w21,
            tc93.atc93w33,
            '系统工资'::text AS lx
           FROM tc93
          WHERE tc93.aae214::text = '1'::text AND tc93.atc931 >= 202012::numeric) unnamed_subquery;
