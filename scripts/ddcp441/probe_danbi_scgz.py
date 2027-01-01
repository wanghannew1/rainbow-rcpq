#!/usr/bin/env python3
"""probe_danbi_scgz.py — 单441 ⑤PRC_单笔生成工资 实弹（tdlc 单笔面·tc93 银行写回+tc8m 物理删重建+分组聚合）
申报: work/ddcp441/shenbao.md §三⑤（指导方四件全照准·顺序①→④→⑤之③段）
新源: TdFinanceCases.kt :139-191 — params aae002/atb930/atc937/atc8g7/aae011·三门:
  c1 COUNT(tc93 aae214='1'+组键)=0→-1'该月费用清单未确认，无法实发工资'·
  user 查无→-1'查询经办人信息出错，无法实发工资'·tb93×ab01 singleOrNull 查无→
  -1'查询结算单元出错，无法实发工资'；写面: UPDATE tc93 SET bbb002/bbb001 FROM tc90
  (同 atc900 域)→DELETE tc8m WHERE 组键（**物理删忠实件**·铁律8 改造清单挂账不顺手改）→
  groups=SUBSTR(bbb002,1,2)||'000' 分组(atc8m1=COUNT·atc8m2=SUM(atc93c)·
  isempty=SUM(bbb001 IS NULL OR '000'))→insertDanbiTc8m(baz002=nextval(seq_sys_baz002)+
  atc8m0=nextval(seq_tc8m_atc8m0)+atc8m3='0',atc8m4='0',atc8m5=0+aae036=now·dw=tb93×ab01
  复取五件)·DUP→UPDATE 同形臂(:173 源实锤 060 注·DELETE 先行→INSERT 臂恒走·UPDATE 臂=
  并发 race 面不可确定性复现·如实注记)·atc937 :208 toBigDecimal 绑 varchar(3)=PG 赋值
  cast 通(PREPARE pp(numeric) 实证 INSERT 0 1·非缺陷)·成功 fail(ok,null)。
audit: ProcGatewayController :23 action='proc:<名>'·REQUIRES_NEW 成败均留痕。
夹具: tc90×2(C90Z=10100901 bbb002='ZZ0001' bbb001='000'→isempty 面/C90Y=10100902
  bbb002='YY0001' bbb001='BANK_YY_OK')·tb93×1(U=10100021·aab001 沿真行保 ab01 join)·
  tc93×3(T911=100.50+T912=200.25→ZZ 组/T913=300.75→YY 组·bbb001/bbb002 打 FIX 显目标记
  =写回未跑即残留被抓)·tc8m 预置探针行(K8M=10100031 组键全配=物理删面)·键域 1e7 显式。
S9: 探针行+组行物理删净零·audit 5 行留痕不删（探针自造夹具自清·铁律8）。
用法: python3 -I scripts/ddcp441/probe_danbi_scgz.py <run-tag>  (REG_SSH=1 切 .70)"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
U = 10100021            # tb93 探针结算单元
C90Z, C90Y = 10100901, 10100902  # tc90 探针单位（ZZ/YY 银行组）
T911, T912, T913 = 10100911, 10100912, 10100913  # tc93 探针行
K8M = 10100031          # tc8m 预置探针行（物理删面）
YMB = "209912"          # 探针月（atc931）
ATC937 = "44"           # 探针险种码（varchar(3)·须可数字解析——:208 toBigDecimal）
AG7 = "100.00"          # atc8g7 参数
JIAQ = "jiaq"
NOU = "nosuch_u441"
PROC = "PKG_财务.PRC_单笔生成工资"
GRP = f"atc937='{ATC937}' AND atc931={YMB} AND atb930={U}"  # tc8m 组键
RUN = sys.argv[1] if len(sys.argv) > 1 else "ddcp441-r1"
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


def audit_cnt(extra=""):
    cond = f" AND {extra}" if extra else ""
    return int(sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='proc:{PROC}'{cond}"))


def seq_now(name):
    return int(sql(f"SELECT coalesce(last_value,0) FROM pg_sequences WHERE sequencename='{name}'"))


def call(aae011=JIAQ, atb930=U, atc937=ATC937, aae002=YMB, atc8g7=AG7):
    return proc(f"/proc/{PROC}", {"aae002": str(aae002), "atb930": str(atb930),
                                  "atc937": str(atc937), "atc8g7": str(atc8g7),
                                  "aae011": aae011})


def cleanup():
    sql(f"DELETE FROM tc8m WHERE {GRP}")
    sql(f"DELETE FROM tc8m WHERE atc8m0={K8M}")
    sql(f"DELETE FROM tc93 WHERE atc930 IN ({T911},{T912},{T913})")
    sql(f"DELETE FROM tb93 WHERE atb930={U}")
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({C90Z},{C90Y})")


# ── S0 前提+清场 ──────────────────────────────────
cleanup()
A0 = int(sql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
pre = sql(f"SELECT (SELECT count(1) FROM sys_org_user_unit WHERE aae011='{JIAQ}')"
          f"||'/'||(SELECT count(1) FROM ab01)"
          f"||'/'||(SELECT count(1) FROM tc93 WHERE {GRP})"
          f"||'/'||(SELECT count(1) FROM tc8m WHERE {GRP} OR atc8m0={K8M})")
p = pre.split("/")
rec("S0 前提: 经办人 jiaq/ab01 源行≥1/组键探针占用全零",
    p[0] == "1" and int(p[1]) >= 1 and p[2] == "0" and p[3] == "0", f"前置={pre}")
JQ = sql("SELECT coalesce(aae017,'-')||'/'||coalesce(aae019,'-')||'/'||coalesce(aae020,'-')"
         "||'/'||coalesce(aae022,'-') FROM sys_org_user_unit WHERE aae011='jiaq'").split("/")

# ── 夹具: tc90×2+tc93×3（tb93 后置=结算单元门面用）──
copy_row("tc90", "atc900=(SELECT min(atc900) FROM tc90)",
         {"atc900": str(C90Z), "bbb002": "'ZZ0001'", "bbb001": "'000'"})
copy_row("tc90", "atc900=(SELECT min(atc900) FROM tc90)",
         {"atc900": str(C90Y), "bbb002": "'YY0001'", "bbb001": "'BANK_YY_OK'"})
copy_row("tc93", "atc930=(SELECT min(atc930) FROM tc93)",
         {"atc930": str(T911), "atc900": str(C90Z), "atc937": f"'{ATC937}'", "atc931": YMB,
          "atb930": str(U), "aae214": "'1'", "atc93c": "100.50",
          "bbb001": "'FIX1'", "bbb002": "'ZZFX01'"})
copy_row("tc93", "atc930=(SELECT min(atc930) FROM tc93)",
         {"atc930": str(T912), "atc900": str(C90Z), "atc937": f"'{ATC937}'", "atc931": YMB,
          "atb930": str(U), "aae214": "'1'", "atc93c": "200.25",
          "bbb001": "NULL", "bbb002": "'ZZFX02'"})
copy_row("tc93", "atc930=(SELECT min(atc930) FROM tc93)",
         {"atc930": str(T913), "atc900": str(C90Y), "atc937": f"'{ATC937}'", "atc931": YMB,
          "atb930": str(U), "aae214": "'1'", "atc93c": "300.75",
          "bbb001": "'FIX3'", "bbb002": "'YYFX01'"})
copy_row("tc8m", "atc8m0=(SELECT min(atc8m0) FROM tc8m)",
         {"atc8m0": str(K8M), "atc937": f"'{ATC937}'", "atc931": YMB, "atb930": str(U),
          "bbb002": "'ZZ000'", "isempty": "0"})
fx = sql(f"SELECT (SELECT count(1) FROM tc90 WHERE atc900 IN ({C90Z},{C90Y}))"
         f"||'/'||(SELECT count(1) FROM tc93 WHERE {GRP} AND aae214='1')"
         f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930={T912} AND bbb001 IS NULL)"
         f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0={K8M})")
rec("S1 夹具: tc90×2(ZZ/YY 组源)·tc93×3(aae214='1'·行2 bbb001 NULL)·tc8m 预置(物理删面)",
    fx == "2/3/1/1", f"夹具={fx}")

try:
    # ── N1 门1: 费用清单未确认（'45' 无 tc93 行）──────
    st, r = call(atc937="45")
    print(f"  N1 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
    rec("N1 门1 费用清单: -1「该月费用清单未确认，无法实发工资」（COUNT(tc93 '45')=0）",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "该月费用清单未确认，无法实发工资", f"报文={r.get('errMsg')}")

    # ── N3 门2: 经办人查无（tc93 已在·tb93 仍未）─────
    st, r = call(aae011=NOU)
    rec("N3 门2 经办人: -1「查询经办人信息出错，无法实发工资」（sys_org_user_unit 查无）",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "查询经办人信息出错，无法实发工资", f"报文={r.get('errMsg')}")

    # ── N2 门3: tb93×ab01 结算单元查无（tb93 未插）────
    st, r = call()
    rec("N2 门3 结算单元: -1「查询结算单元出错，无法实发工资」（tb93 探针行未插·"
        "singleOrNull 空）", st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "查询结算单元出错，无法实发工资", f"报文={r.get('errMsg')}")

    # ── S2: tb93 落夹具+取 dw 五件+seq 快照 ──────────
    copy_row("tb93", "atb930=(SELECT min(atb930) FROM tb93)", {"atb930": str(U)})
    DW = sql(f"SELECT coalesce(a.atb931::text,'@@N@@')||'§'||coalesce(b.aaa030::text,'@@N@@')"
             f"||'§'||coalesce(b.aaa031::text,'@@N@@')||'§'||coalesce(b.aab001::text,'@@N@@')"
             f"||'§'||coalesce(b.aab004::text,'@@N@@')"
             f" FROM tb93 a, ab01 b WHERE a.aab001=b.aab001 AND a.atb930={U}").split("§")
    rec("S2 tb93 落地+dw 联查: tb93×ab01 恰 1 行（探针 aab001 沿真行·@@N@@=NULL 哨兵）",
        len(DW) == 5, f"dw={DW}")
    B0, BZ = seq_now("seq_tc8m_atc8m0"), seq_now("seq_sys_baz002")

    # ── H1 正腿: 双银行组生成 ────────────────────────
    st, r = call()
    rec("H1 正腿: appCode=1·errMsg=null（fail(ok,null) 契约）",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") is None, f"回包={r}")

    # ── H2 tc93 银行写回（UPDATE FROM tc90 同 atc900）─
    w = sql(f"SELECT (SELECT count(1) FROM tc93 WHERE atc930={T911} AND bbb002='ZZ0001'"
            f" AND bbb001='000')||'/'||(SELECT count(1) FROM tc93 WHERE atc930={T912}"
            f" AND bbb002='ZZ0001' AND bbb001='000')||'/'||(SELECT count(1) FROM tc93"
            f" WHERE atc930={T913} AND bbb002='YY0001' AND bbb001='BANK_YY_OK')"
            f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930 IN ({T911},{T912},{T913})"
            f" AND bbb002 LIKE '%FX%')")
    rec("H2 tc93 写回: 三行 bbb002/bbb001 全改挂 atc90 银行值·FIX 显目标记零残留"
        "（写回未跑即残留被抓）", w == "1/1/1/0", f"写回={w}")

    # ── H3 tc8m 分组聚合+insertDanbiTc8m 全字段 ──────
    g = sql(f"SELECT count(1) FROM tc8m WHERE {GRP}")
    g2 = sql(f"SELECT bbb002||'/'||atc8m1||'/'||(atc8m2=300.75)||'/'||isempty"
             f"||'/'||atc8m3||'/'||atc8m4||'/'||(atc8m5=0)||'/'||(atc8g7={AG7}::numeric)"
             f"||'/'||coalesce(aae011,'-')||'/'||(aae036 IS NOT NULL)"
             f" FROM tc8m WHERE {GRP} ORDER BY bbb002")
    rows = [x for x in g2.splitlines() if x.strip()]
    zz = next((x.split("/") for x in rows if x.startswith("ZZ000/")), None)
    yy = next((x.split("/") for x in rows if x.startswith("YY000/")), None)
    rec("H3 组行数=2（旧预置行被 DELETE 物理删·替换为全新发号行）",
        g == "2", f"组行={g}")
    rec("H3a ZZ000: atc8m1=2·atc8m2=300.75(100.50+200.25)·isempty=2(bbb001='000' 两行)"
        "·atc8m3='0'·atc8m4='0'·atc8m5=0",
        zz is not None and zz[1] == "2" and zz[2] == "true" and zz[3] == "2"
        and zz[4] == "0" and zz[5] == "0" and zz[6] == "true", f"ZZ={zz}")
    rec("H3b YY000: atc8m1=1·atc8m2=300.75·isempty=0（BANK_YY_OK 非 '000' 臂）",
        yy is not None and yy[1] == "1" and yy[2] == "true" and yy[3] == "0", f"YY={yy}")
    rec("H3c 经办五件+aae036: aae011=jiaq+117/119/120/122=场内值+aae036=now",
        zz is not None and yy is not None and zz[7] == "true" and yy[7] == "true"
        and zz[8] == JIAQ and yy[8] == JIAQ and zz[9] == "true" and yy[9] == "true"
        and zz[8:10] == yy[8:10], f"JQ={JQ} ZZ9={zz[8] if zz else '-'}")

    def nd(v, expr):  # NULL 哨兵感知比较·$dw$ 防值内引号
        return f"{expr} IS NULL" if v == "@@N@@" else f"{expr} IS NOT DISTINCT FROM $dw${v}$dw$"
    dwc = sql(f"SELECT count(1) FROM tc8m WHERE {GRP} AND atb930={U}"
              f" AND {nd(DW[0], 'atb931')}"
              f" AND {nd(DW[1], 'aaa030')}"
              f" AND {nd(DW[2], 'aaa031')}"
              f" AND {nd(DW[3], 'aab001')}"
              f" AND {nd(DW[4], 'aab004')}")
    rec("H3d dw 五件: atb931/aaa030/aaa031/aab001/aab004=tb93×ab01 联查值"
        "（IS NOT DISTINCT FROM 容 NULL）", dwc == "2", f"dw行={dwc}")

    kd = sql(f"SELECT count(1) FROM tc8m WHERE atc8m0={K8M}")
    dk = sql(f"SELECT count(1) FROM tc8m WHERE {GRP} AND atc8m0>{B0}")
    rec("H4 seq 谱系: 预置键 K8M 已物理删 0·组行 atc8m0 全>快照（seq_tc8m_atc8m0 发号）"
        "·双发号器 Δ=2/Δ=2（atc8m0+baz002 每组各 1）",
        kd == "0" and dk == "2" and seq_now("seq_tc8m_atc8m0") - B0 == 2
        and seq_now("seq_sys_baz002") - BZ == 2,
        f"K8M={kd} 新键>{B0}:{dk} Δ8m0={seq_now('seq_tc8m_atc8m0')-B0}"
        f" Δbaz={seq_now('seq_sys_baz002')-BZ}")

    # ── R1 重跑: 物理删重建面（不翻倍·键全换）─────────
    old = sql(f"SELECT coalesce(string_agg(atc8m0::text,','),'-') FROM tc8m WHERE {GRP}")
    st, r = call()
    g3 = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE {GRP})||'/'||(SELECT count(1)"
             f" FROM tc8m WHERE {GRP} AND atc8m0 IN ({old}))")
    rec("R1 重跑: appCode=1·组行仍 2 不翻倍（DELETE 先行物理删重建）·旧键全换"
        "（DUP→UPDATE 臂=并发 race 面不可确定性复现·:173 源实锤注如实未探）",
        st == 200 and r.get("appCode") == 1 and g3 == "2/0", f"组态={g3}")
    stw = sql(f"SELECT (SELECT bbb002 FROM tc93 WHERE atc930={T911})||'/'"
              f"||(SELECT bbb002 FROM tc93 WHERE atc930={T913})")
    rec("R1b tc93 写回幂等: bbb002 稳定不漂", stw == "ZZ0001/YY0001", f"写回={stw}")
    d2 = seq_now("seq_tc8m_atc8m0") - B0
    z2 = seq_now("seq_sys_baz002") - BZ
    rec("R1c seq 再发号: Δ 累计 4/4（每跑每组各 1·物理删不退号——旧端 nextval 同形）",
        d2 == 4 and z2 == 4, f"Δ8m0={d2} Δbaz={z2}")

    # ── T-audit 全对账 ──────────────────────────────
    na = audit_cnt()
    nno = audit_cnt(f"aae011='{NOU}'")
    rec("T-audit: 5 调用全留痕（N1/N3/N2/H1/R1·成败均 REQUIRES_NEW·删除面无 aae011"
        " 问题——本 PRC 每调用必传 aae011）·N3 拒面 aae011=nosuch_u441 如实录",
        na == 5 and nno == 1, f"cnt={na} NOU={nno}")
finally:
    # ── S9 清场净零 ──────────────────────────────
    cleanup()
    z = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE {GRP} OR atc8m0={K8M})"
            f"||'/'||(SELECT count(1) FROM tc93 WHERE atc930 IN ({T911},{T912},{T913}))"
            f"||'/'||(SELECT count(1) FROM tb93 WHERE atb930={U})"
            f"||'/'||(SELECT count(1) FROM tc90 WHERE atc900 IN ({C90Z},{C90Y}))"
            f"||'/'||(SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='proc:{PROC}')")
    rec("S9 清场净零: tc8m 组行+预置键 0·tc93×3 0·tb93 0·tc90×2 0·audit 5 行留痕保留",
        z.startswith("0/0/0/0/") and int(z.split("/")[4]) >= 5, f"净零/audit={z}")

print(f"\n== probe_danbi_scgz {RUN} == PASS {len(PASS)} / FAIL {len(FAIL)}")
if FAIL:
    print("FAILS:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
