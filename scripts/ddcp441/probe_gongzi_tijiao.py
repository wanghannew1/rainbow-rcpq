#!/usr/bin/env python3
"""probe_gongzi_tijiao.py — 单441 ④PRC_工资提交_批量 实弹（tdlc 主面 flag'1'提交/'2'取消+拒门族）
申报: work/ddcp441/shenbao.md §二④（指导方四件全照准·'3'/'4'/'5' 臂=I147-tdla 财务侧同池
  范围缺省不探·越界 no-op 一腿=同过程返回契约面附注）
新源: TdSettleMisc.kt :707-770 — prmTkey/prmFlag/aae011·user 查无→-1'无法查询到经办人信息'
  ·keys=tkey.split(',') 不 trim（' 123,' 旧 tdlc 形→PG numeric cast 容前导空格）
  ·flag'1' 行内块: 查行失败跳行续行·isempty>0→-1'选中记录中存在银行卡号不正确的人员'
  (整调 RETURN)·atc8m3>'1' 字串比较(NULL 不进)→-1'选中记录中存在工资已发放记录'·
  UPDATE atc8m3='1'+审核六件 aae111/117/119/120/122+aae136=now()
  ·flag'2': atc8m3>='2' COUNT>0→-1'财务已办理工资发放'·SET '0'+同六件
  ·mid-loop 拒=fail(err)→@Transactional rollbackOnly=当次全回滚(旧端 setTitle(null) HTTP500
  回滚形的镜像·有意差异=errMsg 透出可见·281 实弹翻案注 :691-:698)·无 ELSE: 越界静默
  no-op appCode=1 errMsg=null·成功回 fail(ok,null)=appCode=1 errMsg=null。
audit: ProcGatewayController :23 action='proc:<名>'·REQUIRES_NEW 成败均留痕。
夹具: tc8m copy 探针行×4 — G1=10100011(atc8m3='0')·G2=10100012(atc8m3='0')·
  G3=10100013(atc8m3='2' 已发放门面)·G4=10100014(isempty=1 银行卡号门面)·键域 1e7 显式。
S9: 四行物理删净零+audit 9 行留痕不删（探针自造夹具自清·audit 留痕铁律8 不删）。
用法: python3 -I scripts/ddcp441/probe_gongzi_tijiao.py <run-tag>  (REG_SSH=1 切 .70)"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
G1, G2, G3, G4 = 10100011, 10100012, 10100013, 10100014
PROC = "PKG_财务.PRC_工资提交_批量"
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


def m3(key):
    return sql(f"SELECT atc8m3 FROM tc8m WHERE atc8m0={key}")


def six(key):
    return sql(f"SELECT count(1) FROM tc8m WHERE atc8m0={key} AND aae136 IS NOT NULL"
               f" AND aae117='{JQ[0]}' AND aae119='{JQ[1]}' AND aae120='{JQ[2]}' AND aae122='{JQ[3]}'"
               f" AND aae111='jiaq'")


def cleanup():
    sql(f"DELETE FROM tc8m WHERE atc8m0 IN ({G1},{G2},{G3},{G4})")


# ── S0 前提 ────────────────────────────────────────
cleanup()
A0 = int(sql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
pre = sql(f"SELECT (SELECT count(1) FROM sys_org_user_unit WHERE aae011='jiaq')"
          f"||'/'||(SELECT count(1) FROM tc8m)"
          f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0 IN ({G1},{G2},{G3},{G4}))")
p = pre.split("/")
rec("S0 前提: 经办人 jiaq/tc8m 源行≥1/探针键零占用",
    p[0] == "1" and int(p[1]) >= 1 and p[2] == "0", f"前置={pre}")
JQ = sql("SELECT coalesce(aae017,'-')||'/'||coalesce(aae019,'-')||'/'||coalesce(aae020,'-')"
         "||'/'||coalesce(aae022,'-') FROM sys_org_user_unit WHERE aae011='jiaq'").split("/")

# ── 夹具: tc8m copy 探针行×4 ───────────────────────
copy_row("tc8m", "atc8m0=(SELECT min(atc8m0) FROM tc8m)",
         {"atc8m0": str(G1), "atc8m3": "'0'", "isempty": "0"})
copy_row("tc8m", "atc8m0=(SELECT min(atc8m0) FROM tc8m)",
         {"atc8m0": str(G2), "atc8m3": "'0'", "isempty": "0"})
copy_row("tc8m", "atc8m0=(SELECT min(atc8m0) FROM tc8m)",
         {"atc8m0": str(G3), "atc8m3": "'2'", "isempty": "0"})
copy_row("tc8m", "atc8m0=(SELECT min(atc8m0) FROM tc8m)",
         {"atc8m0": str(G4), "atc8m3": "'0'", "isempty": "1"})
fx = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE atc8m0={G1} AND atc8m3='0' AND isempty=0)"
         f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0={G2} AND atc8m3='0')"
         f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0={G3} AND atc8m3='2')"
         f"||'/'||(SELECT count(1) FROM tc8m WHERE atc8m0={G4} AND isempty=1)")
rec("S1 夹具: G1/G2='0'·G3='2'(已发放门面)·G4 isempty=1(银行卡号门面)", fx == "1/1/1/1", f"夹具={fx}")

try:
    # ── T1 提交 flag='1'（前导空格+逗号尾=旧 tdlc 形）──
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G1},", "prmFlag": "1", "aae011": "jiaq"})
    print(f"  T1 POST→HTTP {st} {json.dumps(r, ensure_ascii=False)[:160]}")
    rec("T1 提交单行: appCode=1·errMsg=null（fail(ok,null) 契约）·' 10100011,' 旧形解析容前导空格",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") is None, f"回包={r}")
    w = sql(f"SELECT (SELECT atc8m3 FROM tc8m WHERE atc8m0={G1})||'/'||(SELECT count(1) FROM"
            f" tc8m WHERE atc8m0={G1} AND aae136 IS NOT NULL"
            f" AND aae117='{JQ[0]}' AND aae119='{JQ[1]}' AND aae120='{JQ[2]}' AND aae122='{JQ[3]}'"
            f" AND aae111='jiaq')")
    rec("T2 提交写面: atc8m3 '0'→'1'+审核六件全列(aae111='jiaq'+117/119/120/122=jiaq 场内值"
        "+aae136=now)", w == "1/1", f"末态={w}")
    n1 = audit_cnt("aae011='jiaq'")
    rec("T3 audit: action='proc:PKG_财务.PRC_工资提交_批量'·aae011=jiaq·留痕 +1", n1 == 1, f"cnt={n1}")

    # ── T4 重复提交（'1' 不>'1' 门过=幂等重提面）──────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G1},", "prmFlag": "1", "aae011": "jiaq"})
    rec("T4 幂等重提: appCode=1·atc8m3 留 '1'（门只拒 >'1'·字串比较）",
        st == 200 and r.get("appCode") == 1 and m3(G1) == "1", f"回包={r} m3={m3(G1)}")

    # ── T5 已发放门面（atc8m3='2'）─────────────────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G3},", "prmFlag": "1", "aae011": "jiaq"})
    rec("T5 已发放门: -1「操作失败，原因为选中记录中存在工资已发放记录」·G3 留 '2'",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "操作失败，原因为选中记录中存在工资已发放记录" and m3(G3) == "2",
        f"报文={r.get('errMsg')} m3={m3(G3)}")

    # ── T6 银行卡号门面（isempty>0）────────────────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G4},", "prmFlag": "1", "aae011": "jiaq"})
    rec("T6 银行卡号门: -1「操作失败，原因为选中记录中存在银行卡号不正确的人员」·G4 留 '0'",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "操作失败，原因为选中记录中存在银行卡号不正确的人员" and m3(G4) == "0",
        f"报文={r.get('errMsg')} m3={m3(G4)}")

    # ── T7 mid-loop 拒=当次全回滚（281 翻案镜像面）────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G2},{G4}", "prmFlag": "1", "aae011": "jiaq"})
    rec("T7 mid-loop 拒: 首行 G2 UPDATE 已执行·次行 G4 isempty 拒→rollbackOnly 当次全回滚"
        "→G2 留 '0'（旧端 setTitle(null) HTTP500 回滚形镜像·有意差异=errMsg 透出）",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "操作失败，原因为选中记录中存在银行卡号不正确的人员" and m3(G2) == "0",
        f"报文={r.get('errMsg')} G2={m3(G2)}")

    # ── T8 多行同批（' G1,G2,' 双行过门）────────────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G1},{G2},", "prmFlag": "1", "aae011": "jiaq"})
    rec("T8 多行同批: appCode=1·G1/G2 双行 '1'（G1 复提·G2 首提）",
        st == 200 and r.get("appCode") == 1 and m3(G1) == "1" and m3(G2) == "1",
        f"回包={r} G1={m3(G1)} G2={m3(G2)}")

    # ── T9 取消 flag='2' ──────────────────────────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G1},", "prmFlag": "2", "aae011": "jiaq"})
    rec("T9 取消: appCode=1·G1 '1'→'0'+审核六件刷新（同六件 SET 面）",
        st == 200 and r.get("appCode") == 1 and m3(G1) == "0" and six(G1) == "1",
        f"回包={r} m3={m3(G1)}")

    # ── T10 取消已发放门面（atc8m3>='2' COUNT）───────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G3},", "prmFlag": "2", "aae011": "jiaq"})
    rec("T10 取消已发放门: -1「操作失败，原因为财务已办理工资发放」·G3 留 '2'",
        st == 200 and r.get("appCode") == -1
        and r.get("errMsg") == "操作失败，原因为财务已办理工资发放" and m3(G3) == "2",
        f"报文={r.get('errMsg')} m3={m3(G3)}")

    # ── T11 flag 越界（无 ELSE 静默 no-op 契约面）─────
    st, r = proc(f"/proc/{PROC}", {"prmTkey": f" {G1},", "prmFlag": "9", "aae011": "jiaq"})
    rec("T11 越界 no-op: appCode=1·errMsg=null·G1 留 '0'（旧端无 ELSE 分支镜像·附注面）",
        st == 200 and r.get("appCode") == 1 and r.get("errMsg") is None and m3(G1) == "0",
        f"回包={r} m3={m3(G1)}")

    # ── audit 全对账 ──────────────────────────────
    na = audit_cnt()
    rec("T12 audit 全对账: 9 调用全留痕（T1/T4/T5/T6/T7/T8/T9/T10/T11·成败均 REQUIRES_NEW）"
        "·删除面无 aae011 缺席问题（本 PRC 每调用必传 aae011）", na == 9, f"cnt={na}")
finally:
    # ── S9 清场净零 ──────────────────────────────
    cleanup()
    z = sql(f"SELECT (SELECT count(1) FROM tc8m WHERE atc8m0 IN ({G1},{G2},{G3},{G4}))"
            f"||'/'||(SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='proc:{PROC}')")
    rec("S9 清场净零: tc8m 探针四键 0·audit 9 行留痕保留",
        z.startswith("0/") and int(z.split("/")[1]) >= 9, f"净零/audit={z}")

print(f"\n== probe_gongzi_tijiao {RUN} == PASS {len(PASS)} / FAIL {len(FAIL)}")
if FAIL:
    print("FAILS:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
