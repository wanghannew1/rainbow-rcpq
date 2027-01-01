#!/usr/bin/env python3
"""probe_dianfu.py — 单441 ①垫付族三 PRC 实弹（申请→审核→取消审核→删除 全状态机闭环）
申报: work/ddcp441/shenbao.md（指导方四件全照准·夹具隔离制 §三·顺序 §四①→④→⑤）
新源: TdFinanceCases.kt — 申请 :619-648(门序 经办人→tb96 atb96z>='1'→tb98 COUNT→nextval
  ·INSERT tb98 六件 dstatus='1',aae114='0',atb982='10',atb981=atb961-atb962·tb96z→'2'
  ·报文「垫付成功，垫付金额：【200】元整」money() 去尾零) ·审核 :651-710(toks 前导空格串
  ·flag'1' '10'族 tb96z='2'+atb96x=now()/ '20'族差额门 nCnt<=0→tb96z '1'→'2'·tb98 aae114='1'
  +aae111/117/136/119/120/122; flag'2' '10'族 tc8m 发放流程门 atc8m3>='1' 命中→计失败续行
  ·tb98 aae114='0'+'10'族 tb96z='1',atb962=0·报文「操作成功：N条；操作失败：M条...」)
  ·删除 :712-727(门 aae114='1'→-1'不符合删除条件'·dstatus='-1' 逻辑删+'10'族 tb96z '2'→'1')
audit: ProcGatewayController :23 action='proc:<名>'·AuditLog REQUIRES_NEW 成败均留痕。
夹具: tb96 copy 探针行 atb960=10100001(1e7 域显式·atb96z='1'·atb961=300/atb962=100→atb981=200
  ·atc937='P44'/aae002=209912/atb930=10000001 合成 join 键=tc8m 门隔离)·tb98 走
  seq_tb98_atb980 + '20'族直插行 10100002·tc8m 门探针行 10100003(atc8m3='1')。
S9: tkey 域三表净零+seq 总 Δ=1(申请门在 nextval 前=重复申请腿零耗)+audit 12 行留痕不删。
用法: python3 -I scripts/ddcp441/probe_dianfu.py <run-tag>  (REG_SSH=1 切 .70)"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
P96, P98B, P8M = 10100001, 10100002, 10100003
YM912, UNITP = 209912, 10000001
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


def seq_now():
    v = sql("SELECT last_value||'/'||is_called FROM seq_tb98_atb980").split("/")
    return int(v[0]) + (1 if v[1] == "t" else 0)


def audit_cnt(tag, extra=""):
    cond = f" AND {extra}" if extra else ""
    return int(sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action LIKE '{tag}'{cond}"))


def cleanup():
    sql(f"DELETE FROM tb98 WHERE tkey={P96}")
    sql(f"DELETE FROM tb96 WHERE atb960={P96}")
    sql(f"DELETE FROM tc8m WHERE atc8m0={P8M}")


# ── S0 前提 ────────────────────────────────────────
cleanup()  # 夹具自足: 残留自清
A0 = int(sql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
pre = sql(f"SELECT (SELECT count(1) FROM sys_org_user_unit WHERE aae011='jiaq')"
          f"||'/'||(SELECT count(1) FROM tb96 WHERE atb96z>='1' AND atc937 IS NOT NULL"
          f" AND aae002 IS NOT NULL AND atb930 IS NOT NULL AND atb961 IS NOT NULL)"
          f"||'/'||(SELECT count(1) FROM tb96 WHERE atb960={P96})"
          f"||'/'||(SELECT count(1) FROM tb98 WHERE atb980 IN ({P96},{P98B}) OR tkey={P96})"
          f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0={P8M})"
          f"||'/'||(SELECT count(1) FROM tc8m)")
p = pre.split("/")
rec("S0 前提: 经办人 jiaq/tb96 源行候选≥1/探针键三表零占用/tc8m 源行≥1",
    p[0] == "1" and int(p[1]) >= 1 and p[2:5] == ["0", "0", "0"] and int(p[5]) >= 1, f"前置={pre}")
SRC = sql(f"SELECT min(atb960) FROM tb96 WHERE atb96z>='1' AND atc937 IS NOT NULL"
          f" AND aae002 IS NOT NULL AND atb930 IS NOT NULL AND atb961 IS NOT NULL")
JQ = sql("SELECT coalesce(aae017,'-')||'/'||coalesce(aae019,'-')||'/'||coalesce(aae020,'-')"
         "||'/'||coalesce(aae022,'-') FROM sys_org_user_unit WHERE aae011='jiaq'").split("/")
SEQ0 = seq_now()

# ── 夹具: tb96 copy 探针行 ─────────────────────────
copy_row("tb96", f"atb960={SRC}", {"atb960": str(P96), "atb96z": "'1'",
         "atb961": "300", "atb962": "100", "atb96x": "NULL",
         "atc937": "'P44'", "aae002": str(YM912), "atb930": str(UNITP)})
fx = sql(f"SELECT (SELECT count(1) FROM tb96 WHERE atb960={P96} AND atb96z='1' AND atb961=300"
         f" AND atb962=100 AND atc937='P44' AND aae002={YM912} AND atb930={UNITP} AND atb96x IS NULL)")
rec(f"S1 夹具: tb96 探针行(atb960={P96}·欠费'1'·300/100·合成 join 键 P44/209912/10000001)",
    fx == "1", f"夹具={fx}")

DFSQ = "PKG_财务.PRC_单位垫付申请"
DFSH = "PKG_财务.PRC_单位垫付审核"
DFSC = "PKG_财务.PRC_垫付信息删除"
try:
    # ── A1 申请（写面全列+seq+audit）────────────────
    st, r = proc(f"/proc/{DFSQ}", {"atb960": str(P96), "aae011": "jiaq"})
    print(f"  A1 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
    rec("A1 申请: appCode=1·报文「垫付成功，垫付金额：【200】元整」（atb981=300-100·money 去尾零）",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") == "垫付成功，垫付金额：【200】元整",
        f"报文={r.get('errMsg')}")
    atb980 = sql(f"SELECT atb980 FROM tb98 WHERE tkey={P96}")
    w = sql(f"SELECT count(1) FROM tb98 WHERE atb980={atb980} AND tkey={P96} AND atb981=200"
            f" AND dstatus='1' AND aae114='0' AND atb982='10' AND aae013 IS NULL"
            f" AND aae011='jiaq' AND aae017='{JQ[0]}' AND aae019='{JQ[1]}'"
            f" AND aae020='{JQ[2]}' AND aae022='{JQ[3]}' AND aae036 IS NOT NULL")
    rec("D1 申请写面: tb98 六件全列(dstatus='1'·aae114='0'·atb982='10'·atb981=200·aae013 NULL"
        "·申请经办五件 aae011/017/019/020/022=jiaq 场内实值·aae036 not null)",
        w == "1" and atb980 != "", f"atb980={atb980} 行={w}")
    w96 = sql(f"SELECT atb96z FROM tb96 WHERE atb960={P96}")
    rec("D2 申请写面: tb96.atb96z '1'→'2'（欠费→已申请垫付）", w96 == "2", f"atb96z={w96}")
    d1 = seq_now() - SEQ0
    rec("D3 seq 净 delta=1（nextval(seq_tb98_atb980) 单耗·键域 1e7 段）", d1 == 1, f"Δ={d1}")
    n_a1 = audit_cnt("proc:PKG_财务.PRC_单位垫付申请", "aae011='jiaq'")
    rec("D4 audit 真触发: action='proc:PKG_财务.PRC_单位垫付申请'·aae011=jiaq·留痕 +1",
        n_a1 == 1, f"cnt={n_a1}")

    # ── A2 重复申请（阻断门·nextval 前零耗）─────────
    st, r = proc(f"/proc/{DFSQ}", {"atb960": str(P96), "aae011": "jiaq"})
    c2 = sql(f"SELECT count(1) FROM tb98 WHERE tkey={P96}")
    d2 = seq_now() - SEQ0
    rec("A2 重复申请: appCode=-1「垫付失败，原因为该欠费已申请了垫付」·tb98 仍 1 行·seq 仍 Δ1"
        "（门序在 nextval 前=阻断腿零发号器消耗）",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "垫付失败，原因为该欠费已申请了垫付" and c2 == "1" and d2 == 1,
        f"报文={r.get('errMsg')} cnt={c2} Δ={d2}")

    # ── B1 审核通过 flag='1'（前导空格串=旧端形）─────
    st, r = proc(f"/proc/{DFSH}", {"atb980": f" {atb980}", "flag": "1", "aae011": "jiaq"})
    print(f"  B1 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
    w = sql(f"SELECT (SELECT aae114 FROM tb98 WHERE atb980={atb980})"
            f"||'/'||coalesce((SELECT aae111 FROM tb98 WHERE atb980={atb980}),'-')"
            f"||'/'||(SELECT count(1) FROM tb98 WHERE atb980={atb980} AND aae136 IS NOT NULL"
            f" AND aae117='{JQ[0]}' AND aae119='{JQ[1]}' AND aae120='{JQ[2]}' AND aae122='{JQ[3]}')"
            f"||'/'||(SELECT atb96z||'@'||coalesce(atb96x::text,'-') FROM tb96 WHERE atb960={P96})").split("/")
    rec("B1 审核通过: 报文「操作成功：1条；操作失败：0条...」·tb98 aae114='1'+审核经办五件"
        " aae111/117/119/120/122+aae136·'10'族 tb96z='2'+atb96x=now()",
        st == 200 and r.get("appCode") == 1
        and r.get("errMsg") == "操作成功：1条；操作失败：0条，失败原因为工资已经进入发放流程，不能再操作"
        and w[0:3] == ["1", "jiaq", "1"]
        and w[3].startswith("2@") and w[3] != "2@-",
        f"报文={r.get('errMsg')} 末态={w}")

    # ── C1 删除 while 已审核通过（忠实阻断面）────────
    st, r = proc(f"/proc/{DFSC}", {"atb980": atb980})
    ds = sql(f"SELECT dstatus FROM tb98 WHERE atb980={atb980}")
    rec("C1 删除 while aae114='1': appCode=-1「不符合删除条件，原因为：垫付信息已经审核通过」"
        "·dstatus 不变（门 aae114<>'1' 禁删）",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "不符合删除条件，原因为：垫付信息已经审核通过" and ds == "1",
        f"报文={r.get('errMsg')} dstatus={ds}")

    # ── B2 取消审核 flag='2' ───────────────────────
    st, r = proc(f"/proc/{DFSH}", {"atb980": f" {atb980}", "flag": "2", "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT aae114 FROM tb98 WHERE atb980={atb980})"
            f"||'/'||(SELECT count(1) FROM tb96 WHERE atb960={P96} AND atb96z='1' AND atb962=0)").split("/")
    rec("B2 取消审核: 报文 1/0·tb98 aae114='0'·'10'族 tb96z '2'→'1'+atb962=0",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg", "").startswith("操作成功：1条；操作失败：0条")
        and w == ["0", "1"], f"报文={r.get('errMsg')} 末态={w}")

    # ── B3 '20'族差额门（nCnt≤0→tb96z '1'→'2'）─────
    sql(f"INSERT INTO tb98 (atb980, tkey, atb981, dstatus, aae114, atb982)"
        f" VALUES ({P98B}, {P96}, 300, '1', '0', '20')")
    st, r = proc(f"/proc/{DFSH}", {"atb980": str(P98B), "flag": "1", "aae011": "jiaq"})
    print(f"  B3 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:200]}")
    w = sql(f"SELECT (SELECT aae114 FROM tb98 WHERE atb980={P98B})"
            f"||'/'||(SELECT atb96z FROM tb96 WHERE atb960={P96})").split("/")
    rec("B3 '20'族通过+差额门: atb981=300=nCnt≤0 面→tb96z '1'→'2'（源 :666-673 NVL 和差"
        "−SUM(已审核 atb981)−本行）·tb98 aae114='1'",
        st == 200 and r.get("appCode") == 1 and w == ["1", "2"],
        f"报文={r.get('errMsg')} 末态={w}")

    # ── B3b '20'族取消（无 tb96 回滚臂=忠实面）────────
    st, r = proc(f"/proc/{DFSH}", {"atb980": str(P98B), "flag": "2", "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT aae114 FROM tb98 WHERE atb980={P98B})"
            f"||'/'||(SELECT atb96z FROM tb96 WHERE atb960={P96})").split("/")
    rec("B3b '20'族取消: 报文 1/0·aae114='0'·tb96z 留 '2'（仅'10'族有 tb96 回滚臂源 :697-699"
        "·'20'族取消不动 tb96=旧端语义镜像）",
        st == 200 and r.get("appCode") == 1
        and r.get("errMsg", "").startswith("操作成功：1条；操作失败：0条") and w == ["0", "2"],
        f"报文={r.get('errMsg')} 末态={w}")

    # ── B4 tc8m 发放流程门（'10'族取消计失败续行）────
    st, r = proc(f"/proc/{DFSH}", {"atb980": f" {atb980}", "flag": "1", "aae011": "jiaq"})
    copy_row("tc8m", "atc8m0=(SELECT min(atc8m0) FROM tc8m)",
             {"atc8m0": str(P8M), "atc8m3": "'1'", "atc937": "'P44'",
              "atc931": str(YM912), "atb930": str(UNITP)})
    st, r = proc(f"/proc/{DFSH}", {"atb980": f" {atb980}", "flag": "2", "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT aae114 FROM tb98 WHERE atb980={atb980})"
            f"||'/'||(SELECT atb96z FROM tb96 WHERE atb960={P96})"
            f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0={P8M})").split("/")
    rec("B4 发放流程门: 复审通过后插 tc8m 门探针(atc8m3='1'+join 键)→取消→报文「操作成功：0条；"
        "操作失败：1条，失败原因为工资已经进入发放流程，不能再操作」·tb98 aae114 留 '1'·tb96z 留 '2'"
        "（行级 RAISE→静默续行源 :689-691）",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg", "").startswith("操作成功：0条；操作失败：1条")
        and w == ["1", "2", "1"], f"报文={r.get('errMsg')} 末态={w}")

    # ── B5 撤门后取消（1/0·tb96 回滚）──────────────
    sql(f"DELETE FROM tc8m WHERE atc8m0={P8M}")
    st, r = proc(f"/proc/{DFSH}", {"atb980": f" {atb980}", "flag": "2", "aae011": "jiaq"})
    w = sql(f"SELECT (SELECT aae114 FROM tb98 WHERE atb980={atb980})"
            f"||'/'||(SELECT count(1) FROM tb96 WHERE atb960={P96} AND atb96z='1' AND atb962=0)").split("/")
    rec("B5 撤 tc8m 门后取消: 报文 1/0·aae114='0'·tb96z '2'→'1'+atb962=0",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg", "").startswith("操作成功：1条；操作失败：0条")
        and w == ["0", "1"], f"报文={r.get('errMsg')} 末态={w}")

    # ── C0 删除查无（ORA-01403 忠实报错面）──────────
    st, r = proc(f"/proc/{DFSC}", {"atb980": "10100099"})
    rec("C0 删除查无: appCode=-1「删除垫付信息失败，原因为：未查询到垫付信息ORA-01403: 未找到任何数据」",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "删除垫付信息失败，原因为：未查询到垫付信息ORA-01403: 未找到任何数据",
        f"报文={r.get('errMsg')}")

    # ── C2/C3 删除（逻辑删+'10'族回滚/'20'族不动 tb96）─
    st, r = proc(f"/proc/{DFSC}", {"atb980": atb980})
    w = sql(f"SELECT (SELECT dstatus FROM tb98 WHERE atb980={atb980})"
            f"||'/'||(SELECT atb96z FROM tb96 WHERE atb960={P96})").split("/")
    rec("C2 删除'10'族: 报文「操作成功」·tb98 dstatus='-1'（逻辑删铁律8 面）·tb96z 留 '1'"
        "（回滚门 WHERE atb96z='2' 已不在·幂等）",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") == "操作成功" and w == ["-1", "1"],
        f"末态={w}")
    st, r = proc(f"/proc/{DFSC}", {"atb980": str(P98B)})
    w = sql(f"SELECT (SELECT dstatus FROM tb98 WHERE atb980={P98B})"
            f"||'/'||(SELECT atb96z FROM tb96 WHERE atb960={P96})").split("/")
    rec("C3 删除'20'族: 报文「操作成功」·dstatus='-1'·tb96z 不回滚（仅'10'族有回滚臂源 :720-722）",
        st == 200 and r.get("appCode") == 1 and w == ["-1", "1"], f"末态={w}")

    # ── audit 全对账 ──────────────────────────────
    na, ns, nc = (audit_cnt("proc:PKG_财务.PRC_单位垫付申请"),
                  audit_cnt("proc:PKG_财务.PRC_单位垫付审核"),
                  audit_cnt("proc:PKG_财务.PRC_垫付信息删除"))
    rec("D5 audit 全对账: 申请 2（成败均留痕 REQUIRES_NEW）·审核 7（B1/B2/B3/B3b/B4×2/B5）"
        "·删除 4（C0/C1/C2/C3）·留痕不删",
        (na, ns, nc) == (2, 7, 4), f"申请={na} 审核={ns} 删除={nc}")
finally:
    # ── S9 清场净零 ──────────────────────────────
    cleanup()
    z = sql(f"SELECT (SELECT count(1) FROM tb98 WHERE tkey={P96} OR atb980 IN ({P96},{P98B}))"
            f"||'/'||(SELECT count(1) FROM tb96 WHERE atb960={P96})"
            f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0={P8M})")
    dt = seq_now() - SEQ0
    kept = sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0}")
    rec("S9 清场净零: tb98/tb96/tc8m 探针域 0/0/0·seq 总 Δ=1（全链唯一消耗=申请一次 nextval）"
        f"·audit {kept} 行留痕保留", z == "0/0/0" and dt == 1 and int(kept) >= 13,
        f"净零={z} Δ={dt} audit={kept}")

print(f"\n== probe_dianfu {RUN} == PASS {len(PASS)} / FAIL {len(FAIL)}")
if FAIL:
    print("FAILS:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
