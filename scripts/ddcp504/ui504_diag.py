#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单504 结算差错路径 500→200(appCode/errMsg) 重整 · 红绿双模式探针

病灶(修前·红): PRC_费用结算 待审核守卫命中 → SettleRet 被 catch + setRollbackOnly +
正常 return map(M29 形) → 代理 commit 阶段 UnexpectedRollbackException → HTTP 500,
errMsg 应答丢失; 嵌套腿(PRC_提取上月工资 尾调)同事务链同炸。
修后(绿): 事务层只 throw(SettleRet 穿透=整链回滚零写) → 非事务 facade 转
HTTP 200 + appCode=-1 + errMsg 逐字(旧端 PRM_CODE/PRM_MSG OUT 参数应答形态)。

夹具(自足自清·发号域 1e7 段·与时钟无关):
  ab01 aab001=100000601 ← tb90 atb900=100000602 ← tb93 atb930=100000603
  tc90 atc900=100000604 ← tb91 atb910=100000605(毒化腿 atb91z=100000604, atb912='2')
  tc93 atc930=100000606(atc931=202512, atc937='1', aae214='0')
毒化=单腿 tb91.atb912='2'(待审核) 触发 feeSettle body 守卫
  "该结算单元存在待审核员工信息，不符合结算条件"(源 L2 verbatim 同文)。
库证=六行 to_jsonb 起拍/终拍 diff 空 + 域计数恒定(整链回滚零写·红绿两端均零写,
  差异仅在 HTTP 形态)。cleanup=按 PK 物理删(自产行·夹具自清授权例外)。

用法(池形制=电池 437 位置参·单502 ui502 同形):
  python3 ui504_diag.py [BASE] [RUN] [PGMODE] [--red]
  PGMODE=ssh70 走 .70(ssh psql·BASE 默认 http://172.16.0.70:18080)
  --red = 旧罐(修前 jar): 两腿断 HTTP 500; 默认绿 = 新罐: 200+appCode=-1+errMsg 逐字
.env: BASE/RUN70 亦可 env 形直跑(RUN70=1 等价 PGMODE=ssh70)
"""
import json, os, shlex, subprocess, sys, urllib.error, urllib.parse, urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") \
    else os.environ.get("BASE", "http://localhost:8080")
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: cookie-jar opener 登录(既有 urlopen 调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
MODE = "red" if RED else "green"
RUN70 = PGMODE not in ("local", "") or os.environ.get("RUN70") == "1"

AAB, TB900, TB930, TC900, TB910, TC930 = 100000601, 100000602, 100000603, 100000604, 100000605, 100000606
YM, U, J37 = "202512", "001", "1"
GUARD_MSG = "该结算单元存在待审核员工信息，不符合结算条件"
P_FEE = "PKG_费用结算.PRC_费用结算"
P_EXT = "PKG_费用结算.PRC_提取上月工资"

ok = fail = 0
def chk(label, cond, detail=""):
    global ok, fail
    if cond: ok += 1; print(f"  PASS {label} {detail}")
    else:    fail += 1; print(f"  FAIL {label} {detail}")

def sql(q: str) -> str:
    if RUN70:
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
            capture_output=True, text=True, timeout=60, env={**os.environ, "PGPASSWORD": "rcpq_dev"})
    if r.returncode != 0:
        raise RuntimeError(f"psql rc={r.returncode}: {r.stderr.strip()[:300]} q={q[:120]}")
    return (r.stdout or "").strip()

def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as e:
        raw = ""
        try: raw = e.read().decode("utf-8", "replace")[:400]
        except Exception: pass
        return e.code, {"_raw": raw}

def proc(name, body):
    return post("/proc/" + urllib.parse.quote(name), body)

# ---------- 夹具 ----------
TPL = sql("""SELECT t.aab001, t.atb900, t.atb930 FROM tb93 t
  JOIN tb90 b ON b.atb900=t.atb900 JOIN ab01 a ON a.aab001=t.aab001
  WHERE EXISTS(SELECT 1 FROM tc90 c WHERE c.atb930=t.atb930) LIMIT 1""")
t_aab, t_b900, t_b930 = TPL.split("|")
FIXTURE_SQL = f"""
DELETE FROM tc93 WHERE atc930={TC930};
DELETE FROM tb91 WHERE atb910={TB910};
DELETE FROM tc90 WHERE atc900={TC900};
DELETE FROM tb93 WHERE atb930={TB930};
DELETE FROM tb90 WHERE atb900={TB900};
DELETE FROM ab01 WHERE aab001={AAB};
INSERT INTO ab01  SELECT (jsonb_populate_record(NULL::ab01,  to_jsonb(t) || jsonb_build_object('aab001','{AAB}'))).* FROM ab01  t WHERE aab001='{t_aab}' LIMIT 1;
INSERT INTO tb90  SELECT (jsonb_populate_record(NULL::tb90,  to_jsonb(t) || jsonb_build_object('atb900','{TB900}','aab001','{AAB}'))).* FROM tb90  t WHERE atb900='{t_b900}' LIMIT 1;
INSERT INTO tb93  SELECT (jsonb_populate_record(NULL::tb93,  to_jsonb(t) || jsonb_build_object('atb930','{TB930}','atb900','{TB900}','aab001','{AAB}'))).* FROM tb93  t WHERE atb930='{t_b930}' LIMIT 1;
INSERT INTO tc90  SELECT (jsonb_populate_record(NULL::tc90,  to_jsonb(t) || jsonb_build_object('atc900','{TC900}','atb930','{TB930}'))).* FROM tc90  t WHERE atb930='{t_b930}' LIMIT 1;
INSERT INTO tb91  SELECT (jsonb_populate_record(NULL::tb91,  to_jsonb(t) || jsonb_build_object('atb910','{TB910}','atb91z','{TC900}','atb912','2'))).* FROM tb91 t LIMIT 1;
INSERT INTO tc93  SELECT (jsonb_populate_record(NULL::tc93,  to_jsonb(t) || jsonb_build_object('atc930','{TC930}','atc900','{TC900}','atc931','{YM}','atc937','{J37}','atb930','{TB930}','aae214','0','aab001','{AAB}'))).* FROM tc93 t WHERE atc937='{J37}' LIMIT 1;
"""

def snapshot() -> str:
    """六行全列 to_jsonb + 域计数 —— 零写库证载体"""
    rows = sql(f"""
      SELECT 'ab01', COALESCE((SELECT to_jsonb(t)::text FROM ab01 t WHERE aab001={AAB}),'NA')
      UNION ALL SELECT 'tb90', COALESCE((SELECT to_jsonb(t)::text FROM tb90 t WHERE atb900={TB900}),'NA')
      UNION ALL SELECT 'tb93', COALESCE((SELECT to_jsonb(t)::text FROM tb93 t WHERE atb930={TB930}),'NA')
      UNION ALL SELECT 'tc90', COALESCE((SELECT to_jsonb(t)::text FROM tc90 t WHERE atc900={TC900}),'NA')
      UNION ALL SELECT 'tb91', COALESCE((SELECT to_jsonb(t)::text FROM tb91 t WHERE atb910={TB910}),'NA')
      UNION ALL SELECT 'tc93', COALESCE((SELECT to_jsonb(t)::text FROM tc93 t WHERE atc930={TC930}),'NA')
      UNION ALL SELECT 'cnt_z', (SELECT COUNT(*)::text FROM tb91 WHERE atb91z={TC900})
      UNION ALL SELECT 'cnt_c93', (SELECT COUNT(*)::text FROM tc93 WHERE atb930={TB930})
      UNION ALL SELECT 'cnt_a06', (SELECT COUNT(*)::text FROM ab06 WHERE aab001={AAB})""")
    return rows

def cleanup():
    sql(f"""DELETE FROM tc93 WHERE atc930={TC930}; DELETE FROM tb91 WHERE atb910={TB910};
      DELETE FROM tc90 WHERE atc900={TC900}; DELETE FROM tb93 WHERE atb930={TB930};
      DELETE FROM tb90 WHERE atb900={TB900}; DELETE FROM ab01 WHERE aab001={AAB};""")

def main():
    global fail
    print(f"[ui504] BASE={BASE} RUN70={RUN70} mode={MODE}")
    # S0 夹具就位
    sql(FIXTURE_SQL)
    cnt = sql(f"""SELECT
      (SELECT COUNT(*)::text FROM ab01 WHERE aab001={AAB})||
      (SELECT COUNT(*)::text FROM tb90 WHERE atb900={TB900})||
      (SELECT COUNT(*)::text FROM tb93 WHERE atb930={TB930})||
      (SELECT COUNT(*)::text FROM tc90 WHERE atc900={TC900})||
      (SELECT COUNT(*)::text FROM tb91 WHERE atb910={TB910})||
      (SELECT COUNT(*)::text FROM tc93 WHERE atc930={TC930})""")
    chk("S0 夹具六行=111111", cnt == "111111", f"got {cnt}")
    if cnt != "111111":
        cleanup(); sys.exit(2)
    poison = int(sql(f"""SELECT COUNT(*) FROM tc90 a JOIN tb91 b ON a.atc900=b.atb91z
      AND (b.atb912='2' OR a.atb90r='2') WHERE a.atb930={TB930}"""))
    chk("G1 毒化在证(守卫谓词≥1)", poison >= 1, f"count={poison}")
    confirmed = int(sql(f"SELECT COUNT(*) FROM tc93 WHERE atc931={YM} AND atc937='{J37}' AND atb930={TB930} AND aae214='1'"))
    chk("G2 已确认守卫=0", confirmed == 0)
    nall = int(sql(f"SELECT COUNT(*) FROM tc93 WHERE atc931={YM} AND atc937='{J37}' AND atb930={TB930}"))
    chk("G3 nCntAll=1(跳 roster)", nall == 1)
    u = sql(f"SELECT COUNT(*) FROM sys_org_user_unit WHERE aae011='{U}'")
    chk("G4 测试用户在册", int(u) >= 1, f"aae011={U}")

    pre = snapshot()
    fee_body = {"atb930": str(TB930), "atc931": YM, "atc937": J37, "atc932": "1", "aae011": U}
    ext_body = {"atb930": str(TB930), "atc931": YM, "atc937": J37, "aae011": U}
    try:
        # A 腿: 直调 PRC_费用结算(毒化守卫正症腿)
        st_a, r_a = proc(P_FEE, fee_body)
        # B 腿: 嵌套 PRC_提取上月工资(尾调 feeSettle 同链)
        st_b, r_b = proc(P_EXT, ext_body)
        if MODE == "red":
            chk("A-red 直调费结=HTTP 500", st_a == 500, f"got {st_a} body={str(r_a)[:120]}")
            chk("B-red 嵌套提取=HTTP 500", st_b == 500, f"got {st_b} body={str(r_b)[:120]}")
        else:
            chk("A-green 直调费结=HTTP 200", st_a == 200, f"got {st_a}")
            chk("A-green appCode=-1", r_a.get("appCode") == -1, f"got {r_a.get('appCode')}")
            chk("A-green errMsg 逐字", r_a.get("errMsg") == GUARD_MSG, f"got {r_a.get('errMsg')!r}")
            chk("B-green 嵌套提取=HTTP 200", st_b == 200, f"got {st_b}")
            chk("B-green appCode=-1", r_b.get("appCode") == -1, f"got {r_b.get('appCode')}")
            chk("B-green errMsg 逐字(SettleRet 透传)", r_b.get("errMsg") == GUARD_MSG, f"got {r_b.get('errMsg')!r}")
        # Z 库证: 整链回滚零写(红绿两端均须零写)
        post_snap = snapshot()
        chk("Z1 六行+域计数 零写(pre==post)", pre == post_snap,
            "UNCHANGED" if pre == post_snap else "DIFF:\n" + "\n".join(
              l for l in (pre + "\n" + post_snap).splitlines() if False) )
        if pre != post_snap:
            for a_l, b_l in zip(pre.splitlines(), post_snap.splitlines()):
                if a_l != b_l:
                    key = a_l.split("|", 1)[0]
                    print(f"    [{key}] pre ={a_l[:400]}\n    [{key}] post={b_l[:400]}")
    finally:
        cleanup()
        left = sql(f"""SELECT
          (SELECT COUNT(*)::text FROM ab01 WHERE aab001={AAB})||
          (SELECT COUNT(*)::text FROM tb90 WHERE atb900={TB900})||
          (SELECT COUNT(*)::text FROM tb93 WHERE atb930={TB930})||
          (SELECT COUNT(*)::text FROM tc90 WHERE atc900={TC900})||
          (SELECT COUNT(*)::text FROM tb91 WHERE atb910={TB910})||
          (SELECT COUNT(*)::text FROM tc93 WHERE atc930={TC930})""")
        chk("C1 夹具自清=000000", left == "000000", f"got {left}")
    print(f"[ui504] rc={'0' if fail==0 else '1'} ok={ok} fail={fail}")
    sys.exit(0 if fail == 0 else 1)

if __name__ == "__main__":
    main()
