#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_261_fixcheck.py — 261 修复批·修后同输入重放复验(裁1 默认值四列+裁2 bae 缺章)

§一验收两腿(261 指导单):
  Leg A(裁1 默认值四列·两侧等值): PG=API REQ-tdaa_cont-Save 新签保存腿(Hibernate @DynamicInsert
    省略 NULL 列→吃 PG DDL DEFAULT·scripts/db/261_defaults_fix.sql) vs ORA=同形状最小
    INSERT 省略四列(吃 Oracle DDL DEFAULT·ATB90A/B=0+ATB90C='0'+ATB90AD='1' 实锚
    work/ddcp257/defaults_fix_evidence.md)→逐列比对两侧等值。
  Leg B(裁2 bae 缺章): 同一保存腿 tb91 载荷带 operBae 五件(approval.js tdaaSave 同形)
    →saveAgreement 同构回填 tb90(TdaProtocolCases 裁2 补丁)→断 tb90.bae 五件==tb91 行
    bae 五件逐位+bae036=当日(旧 xinqsh resetForm :62-69 BAE036=DB 时间语义)。

恒行(冒烟桩十三课·段位谓词有界+自产物即产即清):
  - PG atb900=SEQ 1e7 段自产(响应捕获 pk·按 pk 清); tb91=SEQ 5e7 段自产(按 pk 清);
    ORA=90020001 单键有界(9e7 预留段 90000000-94999999 在册); wb_audit_log 按
    action+当日窗清(interaction 行 aae011/target 均 NULL·裸 target LIKE 撞旧 e2e
    数字巧合课)。终态两侧零残留断言(可复跑)。
恒行③声明(263 单·262 tb91 尾差课): 本探针自产物=批尾自收(业务行按响应 pk 精确删
  +audit 按 action+时窗)+零残留断言=运行时化本体, 复跑自产物恒=0。
用法: python3 scripts/probe_261_fixcheck.py
输出: work/ddcp261/fixcheck_261.json
"""
import datetime, json, os, subprocess, sys, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = "http://localhost:8080"
W = os.path.join(ROOT, "work", "ddcp261")
DB = os.path.join(ROOT, "scripts", "db")
OJ = "/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar"
JAVA8 = "/usr/lib/jvm/java-8-openjdk-amd64/bin/java"
ORA_KEY = 90020001  # ORA 侧单键(9e7 预留段·cleanup_w4 SNAP 全域断言覆盖域)
OPER = {"bae011": "jiaq", "bae017": "4101", "bae019": "贾悫",
        "bae020": "吉林省彩虹人才开发咨询服务有限公司", "bae022": "410100000000"}
TODAY = datetime.date.today().isoformat()

results = []


def check(label, cond, detail=""):
    print(("  PASS " if cond else "  FAIL ") + label + (f"  [{detail}]" if detail else ""))
    results.append((label, bool(cond)))


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=120))


def pg(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-At", "-v", "ON_ERROR_STOP=1", "-c", sql],
                       capture_output=True, text=True,
                       env=dict(os.environ, PGPASSWORD=os.environ.get("PGPASSWORD", "rcpq_dev")))
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:300] + " :: " + sql[:90])
    return r.stdout.strip()


def ora(sql):
    r = subprocess.run([JAVA8, "-cp", ".:" + OJ, "DdcpExec257", sql],
                       capture_output=True, text=True, cwd=DB, timeout=120)
    if "ERROR" in r.stdout:
        raise RuntimeError("ORA FAIL: " + r.stdout[:300] + " :: " + sql[:90])
    return "\n".join(ln for ln in r.stdout.splitlines()
                     if ln and not ln.startswith("OK query")).strip()


# ══ Leg A+B: 新签保存腿重放(PG API 面·@DynamicInsert+裁2 同腿) ══
print("=== Leg A+B: PG 新签保存腿重放(REQ-tdaa_cont-Save) ===")
# 最小形状·四默认列+bae 面全缺(aab001=PG/ORA 双侧 NOT NULL 约束列, 挂存量单位 1)
tb90_payload = {"aab001": 1, "aab004": "对拍261复验单位", "atb90r": "1"}
tb91_payload = dict({"atb911": "11", "atb912": "1", "atb913": "261修复批复验",
                     "aae036": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}, **OPER)
r = post("/interaction/" + urllib.parse.quote("REQ-tdaa_cont-Save"),
         {"tb90": tb90_payload, "tb91": tb91_payload})
saved = r.get("saved") or {}
p90, p910 = saved.get("atb900"), saved.get("atb910")
check("save_leg_resp", bool(p90) and bool(p910), f"atb900={p90} atb910={p910}")
if not (p90 and p910):
    json.dump({"verdict": "FAIL", "reason": "no pks", "resp": r},
              open(os.path.join(W, "fixcheck_261.json"), "w"), ensure_ascii=False)
    sys.exit(1)

# 默认值旗标(数值渲染 0.00/0 形状差归一: NULL=旗标 0 必败·语义等值判据)
row90 = pg(f"SELECT (coalesce(atb90a,-1)=0)::int::text||(coalesce(atb90b,-1)=0)::int::text||"
           f"(coalesce(atb90c,'X')='0')::int::text||(coalesce(atb90ad,'X')='1')::int::text "
           f"FROM tb90 WHERE atb900={p90}")
check("legA_pg_defaults", row90 == "1111", f"atb90a=0/b=0/c='0'/ad='1' flags={row90}")

# 裁2: tb90.bae 五件==tb91 行 bae 五件逐位同构对值 + bae036=当日
q = ("SELECT coalesce(bae011,'N')||'|'||coalesce(bae017,'N')||'|'||coalesce(bae019,'N')||'|'||"
     "coalesce(bae020,'N')||'|'||coalesce(bae022,'N')||'|'||coalesce(to_char(bae036,'YYYY-MM-DD'),'N') FROM {t} WHERE {w}")
b90 = pg(q.format(t="tb90", w=f"atb900={p90}"))
b91 = pg(q.format(t="tb91", w=f"atb910={p910}"))
five = "|".join(OPER[k] for k in ("bae011", "bae017", "bae019", "bae020", "bae022"))
check("legB_tb90_bae", b90 == five + "|" + TODAY, f"tb90={b90}")  # bae036=当日(timestamp 00:00:00 形状取日期)
check("legB_twin_tb91", b91.startswith(five) and b90.startswith(five), f"tb91={b91}")  # 五件同构对值(tb91.bae036 前端不带·不涉裁2)

# ══ Leg A ORA 侧: 同形状最小 INSERT(吃 Oracle DDL DEFAULT) ══
print("=== Leg A: ORA 同形状最小 INSERT ===")
ora(f"INSERT INTO tb90 (atb900, aab001, aab004, atb90r) VALUES ({ORA_KEY}, 1, '对拍261复验单位', '1')")
row_ora = ora(f"SELECT CASE WHEN atb90a=0 THEN 1 ELSE 0 END||CASE WHEN atb90b=0 THEN 1 ELSE 0 END||"
              f"CASE WHEN atb90c='0' THEN 1 ELSE 0 END||CASE WHEN atb90ad='1' THEN 1 ELSE 0 END "
              f"FROM tb90 WHERE atb900={ORA_KEY}")
check("legA_ora_defaults", row_ora == "1111", f"ora flags={row_ora}")
check("legA_sides_equal", row_ora == row90, f"ora={row_ora} pg={row90}")

# ══ 清场(自产物即产即清·有界谓词) ══
# audit 谓词: action+时窗(interaction 通道 audit 行 aae011/target 均 NULL·target LIKE 旧
# e2e 行数字巧合撞子串[11-18 退休停保 prm=10000015 实锚]——双条件防误伤)
AUD_W = (f"(action='interaction:REQ-tdaa_cont-Save' OR target LIKE '%{p90}%' "
         f"OR target LIKE '%{p910}%') AND aae036 > now() - interval '1 day'")
print("=== cleanup ===")
pg(f"DELETE FROM tb91 WHERE atb910={p910}")
pg(f"DELETE FROM tb90 WHERE atb900={p90}")
pg(f"DELETE FROM wb_audit_log WHERE {AUD_W}")
ora(f"DELETE FROM tb90 WHERE atb900={ORA_KEY}")
left_pg = pg(f"SELECT (SELECT count(*) FROM tb90 WHERE atb900={p90})::text||'/'||"
             f"(SELECT count(*) FROM tb91 WHERE atb910={p910})||'/'||"
             f"(SELECT count(*) FROM wb_audit_log WHERE {AUD_W})")
left_ora = ora(f"SELECT count(*) FROM tb90 WHERE atb900={ORA_KEY}")
check("cleanup_zero", left_pg == "0/0/0" and left_ora == "0", f"pg={left_pg} ora={left_ora}")

verdict = "PASS" if all(c for _, c in results) else "FAIL"
os.makedirs(W, exist_ok=True)
json.dump({"verdict": verdict, "date": TODAY,
           "pks": {"tb90": p90, "tb91": p910, "ora_tb90": ORA_KEY},
           "checks": [{"label": l, "pass": c} for l, c in results]},
          open(os.path.join(W, "fixcheck_261.json"), "w"), ensure_ascii=False, indent=1)
print("VERDICT", verdict, f"({sum(c for _, c in results)}/{len(results)})", "-> work/ddcp261/fixcheck_261.json")
sys.exit(0 if verdict == "PASS" else 1)
