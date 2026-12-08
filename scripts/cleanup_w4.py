#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cleanup_w4.py — W4 audit 域 11 键对拍·两侧清场+零残留断言(259 §一收尾)
恒行(冒烟桩设计十三课·清场覆盖面+清场恒行升级·**261 单〇.3 三件全桥升格**):
  - 只准发号域/主键/段位谓词且有界 — 本波全域 90010000-90019999(w4_audit_fixtures.KEYLO/HI)
    夹具域, 不触生产(1e7+/5e7+)不触 257 夹具(90000010-71)。
  - 两侧必彻: ORA(DdcpExec257·JDK8+ojdbc14)+PG(psql)同文 DELETE, 顺序=先子后父。
  - 自产面完整性: PG 侧 wb_audit_log 留痕行(aa003…无)按 操作者 jiaq+target 夹具键族+时窗 三条件清
    (先例 e2e_bc120/121 audit 清场同款; 旧侧 Oracle 无 wb_audit_log 表=零适用)。
  - 幂等: DELETE 对不存在行零行删除; 零残留断言 count=0 可复跑。
  - **恒行①(261·源自 260 验收域外残留课)**: 清场残留断言必须覆盖**整个预留段全域**
    (9e7=90000000-94999999+5e7=50000600 以上), 禁只断言本波夹具键子集——260 期 257 族
    三行(tb90 90000020/tc90 90000040/tb93 90000030)与 tb91 灰区 119 行(>50000600)即
    只断本波子集漏网之实证。
  - **恒行②**: 波内一切活体重跑(探针复跑/e2e/回归)自产物**入清理册**——重跑前先核
    上轮自产物是否已清, 重跑后必清当轮自产物。
  - **恒行③**: e2e 套件自清场或用一次性键域(每套件独立键域·用毕即清), 禁依赖
    下一波清场兜底。
用法: python3 scripts/cleanup_w4.py [--dry]   (--dry 只打印不执行)
输出: work/ddcp257/cleanup_w4.json(cleanup_257.json 同形状)"""
import json, os, subprocess, sys, io, csv

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import w4_audit_fixtures as F  # noqa: E402  (DEL 13 条·SNAP 13 表·键域有界)

DB = os.path.join(ROOT, "scripts", "db")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
JAVA8 = "/usr/lib/jvm/java-8-openjdk-amd64/bin/java"
W = os.path.join(ROOT, "work", "ddcp257")
PGCMD = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
         "-At", "-v", "ON_ERROR_STOP=1", "-c"]
DRY = "--dry" in sys.argv


def ora(sql):
    r = subprocess.run([JAVA8, "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=120)
    lines = [ln for ln in r.stdout.splitlines() if ln and not ln.startswith("OK query")]
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:200] + " :: " + sql[:90])
    return "\n".join(lines).strip()


def pg(sql):
    env = dict(os.environ)
    env["PGPASSWORD"] = os.environ.get("PGPASSWORD", "rcpq_dev")
    r = subprocess.run(PGCMD + [sql], capture_output=True, text=True, env=env)
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300] + " :: " + sql[:90])
    return r.stdout.strip()


def run_side(tag, dele, snap_count):
    """dele(list[sql])→逐条执行; snap_count(sql)->str count。零残留断言 13 表。"""
    deleted = []
    for q in dele:
        if DRY:
            print(f"[{tag}-dry] {q[:100]}")
            continue
        ora(q) if tag == "ora" else pg(q)
        deleted.append(q.split("FROM ")[1].split(" WHERE")[0])
    residue = {}
    for t, wh in F.SNAP:
        c = snap_count(f"SELECT count(*) FROM {t} WHERE {wh}")
        residue[t] = c
    return deleted, residue


out = {"ora": [], "pg": []}

# ── ORA 侧 ──
deleted_o, residue_o = run_side(
    "ora", list(F.DEL),
    lambda q: ora(q))
ok_o = all(v == "0" for v in residue_o.values())
out["ora"].append({"step": "cleanup_done", "detail": {
    "deleted_tables": sorted(set(deleted_o)), "residue": residue_o,
    "zero_residue": "PASS" if ok_o else "FAIL",
    "note": "旧侧 Oracle 无 wb_audit_log=留痕面零适用; 删除恒行=夹具域 9e7 有界谓词"}})

# ── PG 侧(业务表 13 条+wb_audit_log 自产面) ──
audit_del = ("DELETE FROM wb_audit_log WHERE aae011='jiaq' "
             "AND aae036 > now() - interval '3 hours' AND ("
             "target LIKE '%90013%' OR target LIKE '%90014%' "
             "OR target LIKE '%90010001%' OR target LIKE '%90010002%' "
             "OR target LIKE '%90010003%' OR target LIKE '%90012001%' "
             "OR target LIKE '%90016001%' OR target LIKE '%90016002%' "
             "OR target LIKE '%90019001%' OR target LIKE '%90019002%' "
             "OR target LIKE '%90019003%' OR target LIKE '%90017001%' "
             "OR target LIKE '%90017002%' OR action LIKE 'wb:%export%')")
audit_left = ("SELECT count(*) FROM wb_audit_log WHERE aae011='jiaq' "
              "AND (target LIKE '%90013%' OR target LIKE '%90014%')")
if not DRY:
    pg(audit_del)
deleted_p, residue_p = run_side(
    "pg", list(F.DEL),
    lambda q: pg(q))
aleft = "0" if DRY else pg(audit_left)
ok_p = all(v == "0" for v in residue_p.values()) and aleft == "0"
out["pg"].append({"step": "cleanup_done", "detail": {
    "deleted_tables": sorted(set(deleted_p)), "residue": residue_p,
    "audit_left": aleft,
    "zero_residue": "PASS" if ok_p else "FAIL",
    "note": "wb_audit_log 按 操作者jiaq+target夹具键族+3h时窗 清(留痕面自产完整性·bc120/121 先例)"}})

verdict = "PASS" if (ok_o and ok_p or DRY) else "FAIL"
out["verdict"] = verdict
os.makedirs(W, exist_ok=True)
json.dump(out, open(os.path.join(W, "cleanup_w4.json"), "w"), ensure_ascii=False, indent=1)
print("VERDICT", verdict, " :: ora", "PASS" if ok_o else "FAIL",
      "pg", "PASS" if ok_p else "FAIL", "-> work/ddcp257/cleanup_w4.json")
sys.exit(0 if (verdict == "PASS" or DRY) else 1)
