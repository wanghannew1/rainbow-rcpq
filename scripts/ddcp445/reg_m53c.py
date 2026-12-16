#!/usr/bin/env python3
"""reg_m53c.py — 单445 批1 回归 M53 族第三站：weishenbao 双删失败→回滚保留（probe_m53c.py 适配·断言翻向版）
源件: debug/rainbow-rcpq/work/probe_m53c.py (fb 定谳件·8081+rainbow_rcpq_fb·53d2e73)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 625df851(批1 修复态)
修法: Jishu5WsbCases.err() **无条件** setRollbackOnly(硬编码 -1·双删实锚——修前条件型 err 健康事务
  照常提交, DELETE 成真=审核历史丢失)。
翻向(§7.3-3 aa97 站): R1 响应失败面不变(-1 ORA-01403 AA12 缺行·忠实文案)但 aa97_dw/aa97_gr 哨兵行
  **保留 1/1**(修前 0/0 已删成真)。
S9: aa97_dw/aa97_gr 哨兵键域清场全零。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
PROC = "/proc/PKG_缴费基数.PRC_社保未申报"
YM, U30, U20 = "2026", "2", "M53C单元"     # aae001=年, 真实户头, 哨兵单元编码
RUN = sys.argv[1] if len(sys.argv) > 1 else "ddcp445-r1"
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
        print("SQL-ERR:", q[:120], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def proc(body):
    url = BASE + urllib.parse.quote(PROC)
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


def state():
    dw = sql(f"SELECT count(1) FROM aa97_dw WHERE aaa100='{U20}' AND aae001={YM} AND aaa030={U30}")
    gr = sql(f"SELECT count(1) FROM aa97_gr WHERE aaa100='{U20}' AND aae001={YM} AND aaa030={U30}")
    return dw, gr


def fixture():
    fid = int(sql("SELECT COALESCE(max(fid),0)+10 FROM aa97_dw"))
    cid = int(sql("SELECT COALESCE(max(cid),0)+10 FROM aa97_gr"))
    a9 = int(sql("SELECT COALESCE(max(atc900),0)+10 FROM aa97_gr"))
    aac = int(sql("SELECT COALESCE(max(aac001),0)+10 FROM aa97_gr"))
    sql(f"INSERT INTO aa97_dw (fid, aae001, aaa030, aaa100, xz, psum) "
        f"VALUES ({fid}, {YM}, {U30}, '{U20}', '1', 1)")
    sql(f"INSERT INTO aa97_gr (cid, fid, atc900, aac001, aae001, aaa030, aaa100, xz, aaa000, bxzt) "
        f"VALUES ({cid}, {fid}, {a9}, {aac}, {YM}, {U30}, '{U20}', '1', 'M53C-GR', '0')")


def cleanup():
    for t in ("aa97_dw", "aa97_gr"):
        sql(f"DELETE FROM {t} WHERE aaa100='{U20}'")


# ── S0 ─────────────────────────────────────────────────────────────────
cleanup()
pre = sql(f"SELECT (SELECT count(1) FROM aa97_dw WHERE aaa100='{U20}')"
          f"||'/'||(SELECT count(1) FROM aa97_gr WHERE aaa100='{U20}')"
          f"||'/'||(SELECT count(1) FROM aa12 WHERE id='{U20}')")
rec("S0 前置: 哨兵键域零+aaa020 哨兵确不在 aa12", pre == "0/0/0", f"占用={pre}")

# ── R1: 翻向——双删回滚保留面 ──────────────────────────────────────────
fixture()
s0 = state()
rec("制数: aa97_dw/aa97_gr 哨兵行各一条(审核历史 witness)", s0 == ("1", "1"), f"dw/gr={s0}")
st, resp = proc({"aae001": YM, "aaa030": U30, "aaa020": U20})
print(f"  [R1 社保未申报] HTTP {st} resp={json.dumps(resp, ensure_ascii=False)[:160] if resp else resp}")
rec("R1 响应失败面: appCode=-1+ORA-01403(AA12 缺行·忠实文案)——修后不变", st == 200 and resp is not None
    and str(resp.get("appCode")) == "-1" and "ORA-01403" in json.dumps(resp, ensure_ascii=False),
    f"resp={json.dumps(resp, ensure_ascii=False)[:120] if resp else resp}")
s1 = state()
rec("R1 翻向主判: aa97_dw/aa97_gr 哨兵行**保留 1/1**(无条件 setRollbackOnly 生效·修前 0/0 双删提交成真)",
    s1 == ("1", "1"), f"dw/gr={s1} (制数后 1/1——err 回滚 DELETE=审核历史保留)")

# ── 定谳(翻向) ─────────────────────────────────────────────────────────
rec("M53c 定谳翻向: weishenbao 失败面=双删回滚保留(失败响应↔删除未持久化·审核历史不再丢失)",
    s1 == ("1", "1"), "哨兵行 1/1 存活")

# ── S9 清场 ────────────────────────────────────────────────────────────
cleanup()
res = sql(f"SELECT (SELECT count(1) FROM aa97_dw WHERE aaa100='{U20}')"
          f"||'/'||(SELECT count(1) FROM aa97_gr WHERE aaa100='{U20}')")
rec("S9 清场全零", res == "0/0", f"residue={res}")

print(f"== reg_m53c {RUN} @ {BASE}: PASS={len(PASS)} FAIL={len(FAIL)} ==")
sys.exit(1 if FAIL else 0)
