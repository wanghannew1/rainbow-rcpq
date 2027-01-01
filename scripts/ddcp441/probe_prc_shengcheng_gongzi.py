#!/usr/bin/env python3
"""probe_prc_shengcheng_gongzi.py — 单469 PRC_生成工资 实弹（tdlc :64 调用面·441 盘点缺省件补测）
申报: work/ddcp469/shenbao.md（指导方四裁全照准 2026-12-18·零实弹令解除）
  ·裁①影响域+夹具照准·dump 路径勘正=rainbowpq/work/pkg_all/PACKAGE_BODY_PKG_财务.sql
  ·裁②九腿照准·勘微⑦ INSERT 臂=24 键（申报首版误数 22·探针以现文 24 键为准）
  ·裁③T8/T9 seq 回滚不撤销口径采认（441 T7 先例）·裁④入库 scripts/ddcp441/+电池 rc=0 不降+双端
新源: TdFinanceCases.kt :47-134（注册 TdFinanceGenProc :825-829 @Transactional）—
  门序=经办人 :51→年月空 :54→格式 :55-56→逐 token: NDF 静默 :60-62→已提交门 :64-70
  (UPDATE tb96y='1'+continue·不 DELETE 不重建·nSum 不计)→DELETE tc8m :72-74(物理删忠实件)
  →银行同步 :76-81(tc93.bbb002/bbb001←tc90 join aae214='1')→未确认门 :82-89(mid-loop
  fail→setRollbackOnly 全回滚)→聚合 :90-96(SUBSTR(bbb002,1,2)||'000' GROUP BY·isempty=
  bbb001 空或'000'计数)→dup 预探测 :98-101→UPDATE 五列 :103-107/INSERT 24 键 :109-122
  (baz002=seq_sys_baz002+atc8m0=seq_tc8m_atc8m0·atc8m3='0'·经办六件·atc937=tb96 原值
  直绑[单501 修 20261218·as?Number 对 varchar 列静默转 null=469 对照表差异实锚已裁真缺陷])
  →tb96y='1' :127→汇总 :130 verbatim「选中N条费用
  记录，共生成N工资记录，其中N条银行卡号有问题」(nSum=走完聚合 token 数·NDF/已提交门不计
  ·nSumCg=组数 dup 臂也+1·nSumSb=isempty>0 组数)→catch :131-32「生成可发工资出错，错误
  信息：…请将错误信息发给维护工程师」。
T7 死支定谳（r2 实拍翻向+dump :996/:1067-1080 亲读·铁律10）: 旧端 DUP 臂=异常驱动
  (INSERT EXCEPTION WHEN DUP_VAL_ON_INDEX THEN UPDATE 五列)·新端=预探测(SELECT COUNT
  先查)——B6-4 翻译改造形·两形运行态等义死支（DELETE 先行清三键域→旧 DUP_VAL 恒不触/
  新 COUNT 恒 0→恒 INSERT 臂）·申报裁②照准的「dup UPDATE 臂」腿改死支定谳腿如实注。
  另 dump :1081-1084 内层 WHEN OTHERS 文案「生成工资发放汇总信息出错{SQLERRM}」新端缺席
  (落外层兜底文案)=防御性死支内差异如实注·本补测单零落刀不改码。
旁证: bc62 结算链探针 PASS 同款汇总文案（work/backup_tidy_20261210/scripts/e2e_bc62_settle.py
  :308+log :35「选中1条…共生成2…1条银行卡号有问题」·组值 CC000/IC000 形）——本单=九腿
  全分支面补测·运行态先例已实证。
夹具: copy_row 键域 102 段(>1e7 seq_offset 域外·同步引擎按 PK 永不触碰) — tb96/tc93/tc90/
  tc8m 四表·atc937 探针串 'PA4' 形(varchar(3) 列宽·首版 'P469A4' 溢出课勘正)·经办人=既有 jiaq 不自插(S0 核在位)。
S9: tc8m(atc8m0 预置键+atb930 探针域)/tc93/tc90/tb96 四域物理删净零+audit 留痕不删
  +seq 净 delta 对账申报（PG 序列非事务性·T8 回滚耗值留置如实注）。
用法: python3 -I scripts/ddcp441/probe_prc_shengcheng_gongzi.py <run-tag>  (REG_SSH=1 切 .70)"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
PROC = "PKG_财务.PRC_生成工资"
YM = "250101"
# 键域 102 段（显式 1e7 外·与 441 的 101 段分池防撞）
A4, A5, A6, A7, A8A, A8B, A_NDF = (10200041, 10200051, 10200061, 10200071,
                                    10200081, 10200082, 10200099)
C4, C5, C6A, C6B, C7, C8A, C8B = (10200041, 10200051, 10200061, 10200062,
                                   10200071, 10200081, 10200082)   # tc93.atc930
U4, U6A, U6B, U7, U8 = 10200041, 10200061, 10200062, 10200071, 10200081  # tc90.atc900
M5, M7 = 10200051, 10200071                              # tc8m 预置键
# atc937 探针串（varchar(3) 列宽·tb96/tc93 同值才命中三键·r1 溢出课=441 列宽必查恒行三现）
K4, K5, K6, K7, K8A, K8B = "PA4", "PA5", "PA6", "PA7", "PA8", "PA9"
# atb930 探针域（tc8m INSERT 行继承·清场键）
B4, B5, B6, B7, B8A, B8B = 10200431, 10200531, 10200631, 10200731, 10200831, 10200841
RUN = sys.argv[1] if len(sys.argv) > 1 else "ddcp469-r1"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ urllib 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单591: cookie-jar 默认 opener——守卫开罐(/proc 五族 401 面)实弹腿带会话
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


def sql(q):
    if SSH70:
        argv = ["ssh", "-o", "BatchMode=yes", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h 127.0.0.1 -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        argv = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(argv, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:160], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def proc(path, body):
    url = BASE + urllib.parse.quote(path)
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


def copy_row(table, src_where, overrides):
    cols = sql(f"SELECT column_name FROM information_schema.columns "
               f"WHERE table_schema='public' AND table_name='{table}' ORDER BY ordinal_position").splitlines()
    serial = set(sql(f"SELECT column_name FROM information_schema.columns WHERE table_schema='public' "
                     f"AND table_name='{table}' AND column_default LIKE '%nextval%'").splitlines())
    ins = [c for c in cols if c not in serial]
    sel = [overrides.get(c, c) for c in ins]
    sql(f"INSERT INTO {table} ({','.join(ins)}) SELECT {','.join(sel)} FROM {table} WHERE {src_where}")


def audit_cnt():
    return int(sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='proc:{PROC}'"))


def sq(seq):
    return int(sql(f"SELECT last_value FROM {seq}"))


def cleanup():
    sql(f"DELETE FROM tc8m WHERE atc8m0 IN ({M5},{M7}) OR atb930 IN ({B4},{B5},{B6},{B7},{B8A},{B8B})")
    sql(f"DELETE FROM tc93 WHERE atc930 IN ({C4},{C5},{C6A},{C6B},{C7},{C8A},{C8B})")
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({U4},{U6A},{U6B},{U7},{U8})")
    sql(f"DELETE FROM tb96 WHERE atb960 IN ({A4},{A5},{A6},{A7},{A8A},{A8B})")


def mk_tb96(key, k937, b930, aae002, y="0"):
    copy_row("tb96", "atb960=(SELECT min(atb960) FROM tb96)",
             {"atb960": str(key), "atb96y": f"'{y}'", "atc937": f"'{k937}'",
              "atb930": str(b930), "aae002": str(aae002)})


def mk_tc93(key, u900, k937, b930, aae002, bbb002, bbb001, amt, a214="1"):
    copy_row("tc93", "atc930=(SELECT min(atc930) FROM tc93)",
             {"atc930": str(key), "atc900": str(u900), "atc937": f"'{k937}'",
              "atb930": str(b930), "atc931": str(aae002), "aae214": f"'{a214}'",
              "bbb002": f"'{bbb002}'", "bbb001": f"'{bbb001}'", "atc93c": str(amt)})


def mk_tc90(key, bbb002, bbb001):
    copy_row("tc90", "atc900=(SELECT min(atc900) FROM tc90)",
             {"atc900": str(key), "bbb002": f"'{bbb002}'", "bbb001": f"'{bbb001}'"})


def mk_tc8m(key, k937, aae002, b930, m3, g7, bbb002="CC000", m1=None, m2=None):
    ov = {"atc8m0": str(key), "atc937": f"'{k937}'", "atc931": str(aae002),
          "atb930": str(b930), "atc8m3": f"'{m3}'", "atc8g7": str(g7),
          "bbb002": f"'{bbb002}'", "isempty": "0"}
    if m1 is not None:
        ov["atc8m1"] = str(m1)
    if m2 is not None:
        ov["atc8m2"] = str(m2)
    copy_row("tc8m", "atc8m0=(SELECT min(atc8m0) FROM tc8m)", ov)


# ── S0 前提 ────────────────────────────────────────
cleanup()
A0 = int(sql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
pre = sql(f"SELECT (SELECT count(1) FROM sys_org_user_unit WHERE aae011='jiaq')"
          f"||'/'||(SELECT count(1) FROM tb96)"
          f"||'/'||(SELECT count(1) FROM tc93)"
          f"||'/'||(SELECT count(1) FROM tc90)"
          f"||'/'||(SELECT count(1) FROM tc8m)"
          f"||'/'||(SELECT count(1) FROM tb96 WHERE atb960 IN ({A4},{A5},{A6},{A7},{A8A},{A8B},{A_NDF}))"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930 IN ({C4},{C5},{C6A},{C6B},{C7},{C8A},{C8B}))")
p = pre.split("/")
rec("S0 前提: jiaq=1·tb96/tc93/tc90/tc8m 源行≥1·探针 102 段零占用",
    p[0] == "1" and int(p[1]) >= 1 and int(p[2]) >= 1 and int(p[3]) >= 1
    and int(p[4]) >= 1 and p[5] == "0" and p[6] == "0", f"前置={pre}")
JQ = sql("SELECT coalesce(aae017,'-')||'/'||coalesce(aae019,'-')||'/'||coalesce(aae020,'-')"
         "||'/'||coalesce(aae022,'-') FROM sys_org_user_unit WHERE aae011='jiaq'").split("/")

try:
    # ── T1 经办人门 ────────────────────────────────
    st, r = proc(f"/proc/{PROC}", {"atb960": str(A_NDF), "atc8g7": YM, "aae011": "zzz_probe_none"})
    rec("T1 经办人门: -1「查询经办人信息出错，无法生成工资」·零写入",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "查询经办人信息出错，无法生成工资", f"报文={r.get('errMsg')}")

    # ── T2 年月空门 ────────────────────────────────
    st, r = proc(f"/proc/{PROC}", {"atb960": str(A_NDF), "atc8g7": "", "aae011": "jiaq"})
    rec("T2 年月空门: -1「生成工资出错，原因为工资发放年月不能为空」·零写入",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "生成工资出错，原因为工资发放年月不能为空", f"报文={r.get('errMsg')}")

    # ── T3 年月格式门两支 ──────────────────────────
    st, r = proc(f"/proc/{PROC}", {"atb960": str(A_NDF), "atc8g7": "25010", "aae011": "jiaq"})
    rec("T3a 格式门长度5: -1「生成工资出错，原因为工资发放年月格式不正确」",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "生成工资出错，原因为工资发放年月格式不正确", f"报文={r.get('errMsg')}")
    st, r = proc(f"/proc/{PROC}", {"atb960": str(A_NDF), "atc8g7": "25010x", "aae011": "jiaq"})
    rec("T3b 格式门非数字: 同文案（toBigDecimalOrNull null）",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "生成工资出错，原因为工资发放年月格式不正确", f"报文={r.get('errMsg')}")

    # ── T4 NDF 静默续+主链（混串）──────────────────
    mk_tb96(A4, K4, B4, 249941)
    mk_tc93(C4, U4, K4, B4, 249941, "990001", "999", 120)
    mk_tc90(U4, "CC1234", "102")
    z4 = f"(SELECT atb96y FROM tb96 WHERE atb960={A4})||'/'||(SELECT count(1) FROM tb96 WHERE atb960={A_NDF})"
    sq4b, sqm4b = sq("seq_sys_baz002"), sq("seq_tc8m_atc8m0")
    st, r = proc(f"/proc/{PROC}", {"atb960": f"{A_NDF},{A4}", "atc8g7": YM, "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE atb930={B4} AND bbb002='CC000' AND atc8m1=1"
            f" AND atc8m2=120 AND isempty=0 AND atc8g7={YM} AND atc8m3='0' AND atc8m4='0'"
            f" AND atc8m5=0 AND atc931=249941 AND atc937='{K4}'"
            f" AND aae011='jiaq' AND aae017='{JQ[0]}' AND aae019='{JQ[1]}' AND aae020='{JQ[2]}'"
            f" AND aae022='{JQ[3]}' AND aae036 IS NOT NULL)"
            f"||'/'||(SELECT bbb002 FROM tc93 WHERE atc930={C4})"
            f"||'/'||{z4}")
    ww = w.split("/")
    d4b, dm4 = sq("seq_sys_baz002") - sq4b, sq("seq_tc8m_atc8m0") - sqm4b
    rec("T4 NDF 静默+主链: appCode=1「选中1条费用记录，共生成1工资记录，其中0条银行卡号有问题」"
        "·NDF 不计·tc8m 一行(24 键: 组聚合+tb96 维度+atc937 真值直绑[501 修]+经办六件)"
        "·tc93 回写 CC1234(6 位列宽真形)·tb96y='1'·seq Δ=+1/+1",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") ==
        "选中1条费用记录，共生成1工资记录，其中0条银行卡号有问题"
        and ww[0] == "1" and ww[1] == "CC1234" and ww[2:] == ["1", "0"]
        and d4b == 1 and dm4 == 1, f"末态={w} seq={d4b}/{dm4} 报文={r.get('errMsg')}")

    # ── T5 已提交门（tc8m atc8m3='2' 预置）──────────
    mk_tb96(A5, K5, B5, 249951)
    mk_tc8m(M5, K5, 249951, B5, "2", 240101)
    fx5 = sql(f"SELECT count(1) FROM tc8m WHERE atc8m0={M5} AND atc8m3='2' AND atc8g7=240101")
    rec("S-fx5 夹具: tc8m 预置行 atc8m3='2'+旧年月 240101", fx5 == "1", f"fx={fx5}")
    sq5b = sq("seq_sys_baz002")
    st, r = proc(f"/proc/{PROC}", {"atb960": str(A5), "atc8g7": YM, "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT atb96y FROM tb96 WHERE atb960={A5})||'/'||(SELECT atc8m3||'/'||atc8g7"
            f" FROM tc8m WHERE atc8m0={M5})")
    d5b = sq("seq_sys_baz002") - sq5b
    rec("T5 已提交门: appCode=1「选中0条…共生成0…其中0条…」·tb96y='1'(:69)·tc8m 原行原样"
        "(不 DELETE 不重建·'2'+240101 不动)·nSum 不计·seq Δ=0",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") ==
        "选中0条费用记录，共生成0工资记录，其中0条银行卡号有问题"
        and w == "1/2/240101" and d5b == 0, f"末态={w} seq={d5b} 报文={r.get('errMsg')}")

    # ── T6 主链 INSERT 双组 ────────────────────────
    mk_tb96(A6, K6, B6, 249961)
    mk_tc93(C6A, U6A, K6, B6, 249961, "990001", "999", 100)
    mk_tc93(C6B, U6B, K6, B6, 249961, "990002", "888", 250)
    mk_tc90(U6A, "CC1234", "102")
    mk_tc90(U6B, "IC9876", "201")
    fx6 = sql(f"SELECT (SELECT count(1) FROM tc93 WHERE atc937='{K6}' AND aae214='1')"
              f"||'/'||(SELECT count(1) FROM tc8m WHERE atb930={B6})")
    rec("S-fx6 夹具: tc93 两行(aae214='1')·tc8m 域零", fx6 == "2/0", f"fx={fx6}")
    sq6b, sqm6b = sq("seq_sys_baz002"), sq("seq_tc8m_atc8m0")
    st, r = proc(f"/proc/{PROC}", {"atb960": str(A6), "atc8g7": YM, "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT count(1) FROM tc8m m JOIN tb96 t ON t.atb960={A6}"
            f" AND m.atb930=t.atb930 AND m.atb931=t.atb931 AND m.aaa030=t.aaa030"
            f" AND m.aaa031=t.aaa031 AND m.aab001=t.aab001 AND m.aab004=t.aab004"
            f" AND m.atc8g7={YM} AND m.atc8m3='0' AND m.atc8m4='0' AND m.atc8m5=0"
            f" AND m.atc931=249961 AND m.atc937='{K6}' AND m.aae011='jiaq'"
            f" AND m.aae017='{JQ[0]}' AND m.aae019='{JQ[1]}' AND m.aae020='{JQ[2]}'"
            f" AND m.aae022='{JQ[3]}' AND m.aae036 IS NOT NULL)"
            f"||'/'||(SELECT string_agg(bbb002||'|'||atc8m1||'|'||atc8m2||'|'||isempty, ',')"
            f" FROM (SELECT bbb002,atc8m1,atc8m2,isempty FROM tc8m WHERE atb930={B6}"
            f" ORDER BY bbb002) x)"
            f"||'/'||(SELECT string_agg(bbb002||'|'||bbb001, ',')"
            f" FROM (SELECT bbb002,bbb001 FROM tc93 WHERE atc930 IN ({C6A},{C6B})"
            f" ORDER BY atc930) y)"
            f"||'/'||(SELECT atb96y FROM tb96 WHERE atb960={A6})")
    ww = w.split("/")
    d6b, dm6 = sq("seq_sys_baz002") - sq6b, sq("seq_tc8m_atc8m0") - sqm6b
    rec("T6 主链双组: appCode=1「选中1条费用记录，共生成2工资记录，其中0条银行卡号有问题」"
        "·tc8m 两行 CC000(1|100|0)+IC000(1|250|0)·维度六件=tb96 一致·经办六件·atc937 真值直绑[501 修]"
        "·tc93 双行回写 CC1234/102+IC9876/201(6 位列宽真形)·tb96y='1'·seq Δ=+2/+2",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") ==
        "选中1条费用记录，共生成2工资记录，其中0条银行卡号有问题"
        and ww[0] == "2" and ww[1] == "CC000|1|100.00|0,IC000|1|250.00|0"
        and ww[2] == "CC1234|102,IC9876|201" and ww[3] == "1"
        and d6b == 2 and dm6 == 2, f"末态={w} seq={d6b}/{dm6} 报文={r.get('errMsg')}")

    # ── T7 dup 臂死支定谳（r2 实拍翻向·dump :996/:1067-1080 亲读·铁律10）──
    mk_tb96(A7, K7, B7, 249971)
    mk_tc93(C7, U7, K7, B7, 249971, "990003", "000", 300)
    mk_tc90(U7, "CC1234", "000")
    mk_tc8m(M7, K7, 249971, B7, "0", 240101, m1=99, m2=99)
    fx7 = sql(f"SELECT count(1) FROM tc8m WHERE atc8m0={M7} AND bbb002='CC000' AND atc8m1=99"
              f" AND atc8m2=99 AND atc8g7=240101")
    rec("S-fx7 夹具: tc8m 预置 dup 形行(bbb002='CC000'+旧值 99/99+三键同 token)", fx7 == "1", f"fx={fx7}")
    sq7b, sqm7b = sq("seq_sys_baz002"), sq("seq_tc8m_atc8m0")
    st, r = proc(f"/proc/{PROC}", {"atb960": str(A7), "atc8g7": YM, "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE atc8m0={M7})"
            f"||'/'||(SELECT atc8m0||'/'||atc8m1||'/'||atc8m2||'/'||atc8g7||'/'||isempty||'/'||bbb002"
            f"||'/'||atc8m3 FROM tc8m WHERE atb930={B7})"
            f"||'/'||(SELECT atb96y FROM tb96 WHERE atb960={A7})")
    ww7 = w.split("/")
    d7b, dm7 = sq("seq_sys_baz002") - sq7b, sq("seq_tc8m_atc8m0") - sqm7b
    rec("T7 dup 臂死支定谳: DELETE :72-74 先行清三键域→预探测 :98-101 恒 0→UPDATE 臂死支"
        "（旧端 dump :996 DELETE 先行+:1070 DUP_VAL_ON_INDEX 异常臂同因恒不触=运行态等义双形"
        "·r2 实拍翻向如实注）·M7 行被三键 DELETE(0)·INSERT 新行(atc8m0=seq 域·五列聚合值"
        "1/300/250101/isempty=1/'CC000'/atc8m3='0')·tb96y='1'·seq Δ=+1/+1",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") ==
        "选中1条费用记录，共生成1工资记录，其中1条银行卡号有问题"
        and len(ww7) == 9 and ww7[0] == "0" and ww7[1] != str(M7) and int(ww7[1]) > 10000000
        and ww7[2] == "1" and ww7[3] == "300.00" and ww7[4] == YM and ww7[5] == "1"
        and ww7[6] == "CC000" and ww7[7] == "0" and ww7[8] == "1"
        and d7b == 1 and dm7 == 1, f"末态={w} seq={d7b}/{dm7} 报文={r.get('errMsg')}")

    # ── T8 未确认门 mid-loop 全回滚 ────────────────
    mk_tb96(A8A, K8A, B8A, 249981)
    mk_tb96(A8B, K8B, B8B, 249982)
    mk_tc93(C8A, U8, K8A, B8A, 249981, "990004", "777", 50)
    mk_tc93(C8B, 0, K8B, B8B, 249982, "990005", "777", 60, a214="0")
    mk_tc90(U8, "CC1234", "102")
    fx8 = sql(f"SELECT (SELECT count(1) FROM tc93 WHERE atc937='{K8A}' AND aae214='1')"
              f"||'/'||(SELECT count(1) FROM tc93 WHERE atc937='{K8B}' AND aae214='0')")
    rec("S-fx8 夹具: A8a 确认行+A8b 未确认行(aae214='0')", fx8 == "1/1", f"fx={fx8}")
    sq8b, sqm8b = sq("seq_sys_baz002"), sq("seq_tc8m_atc8m0")
    st, r = proc(f"/proc/{PROC}", {"atb960": f"{A8A},{A8B}", "atc8g7": YM, "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE atb930 IN ({B8A},{B8B}))"
            f"||'/'||(SELECT string_agg(atb96y,',') FROM (SELECT atb96y FROM tb96"
            f" WHERE atb960 IN ({A8A},{A8B}) ORDER BY atb960) q)"
            f"||'/'||(SELECT bbb002 FROM tc93 WHERE atc930={C8A})")
    d8b, dm8 = sq("seq_sys_baz002") - sq8b, sq("seq_tc8m_atc8m0") - sqm8b
    rec("T8 未确认门: -1「不符合条件，原因为：249982费用清单未确认」·mid-loop fail→"
        "setRollbackOnly 全回滚(首 token A8a 的 DELETE/同步/INSERT 全撤)·tc8m 域零·"
        "tb96y 双'0'·tc93 未回写(初值)·seq Δ=+1/+1 回滚不撤销如实申报(441 T7 先例·裁③)",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "不符合条件，原因为：249982费用清单未确认"
        and w == "0/0,0/990004" and d8b == 1 and dm8 == 1,
        f"末态={w} seq={d8b}/{dm8} 报文={r.get('errMsg')}")

    # ── T9 异常面（非数字 token）──────────────────
    st, r = proc(f"/proc/{PROC}", {"atb960": "10200090x", "atc8g7": YM, "aae011": "jiaq"})
    em = r.get("errMsg") or ""
    rec("T9 异常面: -1「生成可发工资出错，错误信息：…请将错误信息发给维护工程师」"
        "(catch em1 提取·::numeric cast 失败)·零写入",
        st == 200 and r.get("appCode") == -1 and em.startswith("生成可发工资出错，错误信息：")
        and em.endswith("请将错误信息发给维护工程师"), f"报文={em[:120]}")

    # ── audit 全对账 ──────────────────────────────
    na = audit_cnt()
    rec("T-audit 全对账: 10 调用全留痕(T1/T2/T3a/T3b/T4/T5/T6/T7/T8/T9·成败均 REQUIRES_NEW)",
        na == 10, f"cnt={na}")
finally:
    # ── S9 六形清场净零 ──────────────────────────
    cleanup()
    z = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE atc8m0 IN ({M5},{M7})"
            f" OR atb930 IN ({B4},{B5},{B6},{B7},{B8A},{B8B}))"
            f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930 IN ({C4},{C5},{C6A},{C6B},{C7},{C8A},{C8B}))"
            f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({U4},{U6A},{U6B},{U7},{U8}))"
            f"||'/'||(SELECT count(1) FROM tb96 WHERE atb960 IN ({A4},{A5},{A6},{A7},{A8A},{A8B}))"
            f"||'/'||(SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='proc:{PROC}')")
    zz = z.split("/")
    rec("S9 六形清场: tc8m/tc93/tc90/tb96 四域 0·audit 10 行留痕保留",
        zz[:4] == ["0", "0", "0", "0"] and int(zz[4]) >= 10, f"净零/audit={z}")

print(f"\n== probe_prc_shengcheng_gongzi {RUN} == PASS {len(PASS)} / FAIL {len(FAIL)}")
if FAIL:
    print("FAILS:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
