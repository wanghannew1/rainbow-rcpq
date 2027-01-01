#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_l43_whitelist.py — 单505 L43 白名单批·bug-present 探针腿前置（两跑对照形）。
════════════════════════════════════════════════════════════════════════
病灶(ledger :18/:95 L43 档·fb-r4 10/0 定谳复认·考据件=认领件 20261218-505 §一):
  /interaction/REQ-tdcl_dialog_mod-U → TdcBatchCases.saveAa97(:96-101 INSERT 列名
  原样内插 `INSERT INTO aa97 (${cols})`·:104-108 UPDATE SET $k=)=列名注入面·
  伪列键(本探针用 "aaa300=(SELECT 1)--")→bindCol→typeOf→queryForObject
  (information_schema) 0 行先抛 EmptyResultDataAccessException(实参先求值=写从未
  执行·零残留·陈值不动=偶然防线非显式设计)→非网关三类接收面=500 裸栈。
修复(单505·f9 504 签收函队列令+两裁): fields.keys ⊆ information_schema.columns
  白名单→越界键 ConvException→既有 catch→200 信封 error/code=-30001(L47② 同法)。
两跑对照(probe_m09 镜像翻向先例形·f9 裁①「勿做修前无法实证的腿」):
  pre  = bug-present 修前跑(A 腿=500 裸栈形绿=bug 在案实证)
  post = 修后翻向跑(同 A 腿=200 信封形绿=翻向实证·B 腿值面零回归恒真)
跑法: cd /home/ubuntu/github/rainbow-rcpq && timeout 600 python3 -u \
  scripts/ddcp505/probe_l43_whitelist.py [BASE] [RUN] local|ssh70 pre|post \
  2>&1 | tee work/ddcp505/probe_l43_whitelist_<tag>_<run>_<phase>.log
  BASE 默认 http://localhost:8080 ; .70 实弹 http://172.16.0.70:18080 (RUN441 形
  REG_BASE+REG_SSH 由 battery 注入·单跑手传 BASE)。
夹具(清场铁规: 只准发号域>1e7·自插自清·sync 集合外=seq_offset :47「aa97 不在同步
  集合无覆盖风险」): aae001=4491(4 位域·numeric(4)·生产 max=2026) AND aaa970>1e7
  谓词域·NOT NULL 三列(aaa970/atc900/aac001)全带·aaa305=numeric(12)。
TZ 无涉(无时间列断言)。
"""
import json, os, shlex, subprocess, sys, urllib.request

# 双形参: ①手跑全参形 [BASE] [RUN] local|ssh70 pre|post(pre/post 显式=bug-present 两跑
# 对照制·505 裁①) ②battery RUN441 形 [RUN](REG_BASE/REG_SSH env·L43_PHASE 默认 post=
# 电池腿恒修后回归面·pre 只许手跑显式·505 签收勘微随批自更 2026-12-19)
if len(sys.argv) >= 5:
    BASE, RUN, PGMODE, PHASE = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    if PGMODE not in ("local", "ssh70") or PHASE not in ("pre", "post"):
        print("REFUSE: 用法 probe_l43_whitelist.py [BASE] [RUN] local|ssh70 pre|post")
        sys.exit(4)
else:
    RUN = sys.argv[1] if len(sys.argv) > 1 else "run1"
    BASE = os.environ.get("REG_BASE", "http://localhost:8080")
    PGMODE = "ssh70" if os.environ.get("REG_SSH") == "1" else "local"
    PHASE = os.environ.get("L43_PHASE", "post")
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ urllib 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单591: cookie-jar 默认 opener——守卫开罐 /interaction POST 401 面收口
DSN = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]
MARK = "探针505l43"
REQ = "REQ-tdcl_dialog_mod-U"
AE001 = 4491                       # 夹具单位域(4 位·生产 max=2026)
K9 = 149200000                     # aaa970 域基(>1e7)
FAKE = "aaa300=(SELECT 1)--"       # 伪列键(fb-r4 同族形)
NP, NF = 0, 0

def psql_args(q):
    if PGMODE == "ssh70":
        return SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    return ["psql", DSN, "-tAc", q]

def sql(q):
    r = subprocess.run(psql_args(q), capture_output=True, text=True, timeout=60)
    return (r.stdout or "").strip()

def post(payload):
    req = urllib.request.Request(BASE + "/interaction/" + REQ,
        data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"raw": body[:300]}

def rec(name, ok, note=""):
    global NP, NF
    tag = "✅" if ok else "❌"
    if ok: NP += 1
    else: NF += 1
    print(f"{tag} {name}" + (f" — {note}" if note else ""))

def dom():
    return sql(f"SELECT count(*) FROM aa97 WHERE aae001={AE001} AND aaa970>{K9}")

def nnum(s):
    """numeric(12,2) ::text 尾零归一('5555.00'→'5555'·r1 课: 字符串直比 scale 失配)"""
    s = (s or "").strip()
    return s.rstrip("0").rstrip(".") if "." in s else s

def resid(aac):
    return sql(f"SELECT count(*) FROM aa97 WHERE aae001={AE001} AND aaa970>{K9} "
               f"AND aac001={aac}")

def ins_fixture(k, aac, a305):
    sql(f"INSERT INTO aa97 (aaa970,atc900,aac001,aae001,aaa305) "
        f"VALUES ({K9+k},{K9+k+1},{aac},{AE001},{a305})")

def a305_of(k):
    return sql(f"SELECT aaa305::text FROM aa97 WHERE aaa970={K9+k}")

# ── S0 域拍+自清 ──
if dom() != "0":
    sql(f"DELETE FROM aa97 WHERE aae001={AE001} AND aaa970>{K9}")
rec("S0 aa97 探针域空(aae001=4491 AND aaa970>1e7)", dom() == "0", f"count={dom()}")

# ── A1/A2 INSERT 路 伪列键(bug-present 面·pre=500 裸栈 / post=200 信封翻向) ──
st, b = post({"aa97": {"aae001": AE001, "aac001": K9+11, "aaa970": K9+11,
                       "atc900": K9+12, FAKE: "1"}})
if PHASE == "pre":
    rec("A1 INSERT 伪列键 → 500 裸栈(防线偶然·bug-present)",
        st == 500 and isinstance(b, dict) and b.get("error") == "Internal Server Error",
        f"st={st} body={json.dumps(b, ensure_ascii=False)[:160]}")
else:
    ok = (st == 200 and isinstance(b.get("saved"), dict)
          and "未登记列键" in str(b["saved"].get("error")) and b["saved"].get("code") == -30001
          and FAKE in str(b["saved"].get("error")))
    rec("A1 INSERT 伪列键 → 200 信封 -30001(白名单翻向)",
        ok, f"st={st} body={json.dumps(b, ensure_ascii=False)[:160]}")
rec("A2 aa97 零残留=INSERT 未执行", dom() == "0", f"count={dom()}")

# ── A3/A4 UPDATE 路 混合键(合法 aaa305+伪列键·半程零写两跑恒真) ──
ins_fixture(21, K9+23, 5555)
st, b = post({"aa97": {"aae001": AE001, "aac001": K9+23, "aaa970": K9+21,
                       "aaa305": "9999", FAKE: "1"}})
if PHASE == "pre":
    rec("A3 UPDATE 混合伪列键 → 500 裸栈(防线偶然·bug-present)",
        st == 500 and isinstance(b, dict) and b.get("error") == "Internal Server Error",
        f"st={st} body={json.dumps(b, ensure_ascii=False)[:160]}")
else:
    ok = (st == 200 and isinstance(b.get("saved"), dict)
          and "未登记列键" in str(b["saved"].get("error")) and b["saved"].get("code") == -30001)
    rec("A3 UPDATE 混合伪列键 → 200 信封 -30001(白名单翻向)",
        ok, f"st={st} body={json.dumps(b, ensure_ascii=False)[:160]}")
rec("A4 合法列陈值 5555 不变=半程零写(pre=回滚/post=前置拒)",
    nnum(a305_of(21)) == "5555", f"aaa305={a305_of(21)}")

# ── B 腿 L47② 值面回归(两跑恒真·472b/495 修法不回撤) ──
st, b = post({"aa97": {"aae001": AE001, "aac001": K9+31, "aaa970": K9+31,
                       "atc900": K9+32, "aaa305": "abc"}})
rec("B1 INSERT 垃圾 'abc' → 200 信封 error/code=-30001(L47② 值面恒真)",
    st == 200 and isinstance(b.get("saved"), dict)
    and "格式不正确" in str(b["saved"].get("error")) and b["saved"].get("code") == -30001,
    f"st={st} body={json.dumps(b, ensure_ascii=False)[:140]}")
rec("B2 B1 尝试键零残留=整批回滚(定点谓词·域内夹具行不算)", resid(K9+31) == "0", f"count={resid(K9+31)}")
ins_fixture(41, K9+43, 8888)
rec("B3 对照 '8888' → 落库 8888(有效面完好)", nnum(a305_of(41)) == "8888", f"aaa305={a305_of(41)}")
st, b = post({"aa97": {"aae001": AE001, "aac001": K9+43, "aaa970": K9+41,
                       "aaa305": "O.16"}})
rec("B4 UPDATE 垃圾 'O.16' → 200 信封(值面恒真)",
    st == 200 and isinstance(b.get("saved"), dict) and b["saved"].get("code") == -30001,
    f"st={st} body={json.dumps(b, ensure_ascii=False)[:140]}")
rec("B4b 陈值 8888 不变=半程回滚生效", nnum(a305_of(41)) == "8888", f"aaa305={a305_of(41)}")
st, b = post({"aa97": {"aae001": AE001, "aac001": K9+51, "aaa970": K9+51,
                       "atc900": K9+52, "aaa305": ""}})
rec("B5 INSERT 空串 → inserted + aaa305 NULL(空值→NULL 绑定面)",
    st == 200 and isinstance(b.get("saved"), dict) and b["saved"].get("saved") == "inserted"
    and a305_of(51) == "", f"st={st} aaa305='{a305_of(51)}'")
st, b = post({"aa97": {"aae001": AE001, "aac001": K9+61, "aaa970": K9+61,
                       "atc900": K9+62, "aaa305": None}})
rec("B6 INSERT JSON null → inserted + aaa305 NULL(改前 'null' 串暗病已修面)",
    st == 200 and isinstance(b.get("saved"), dict) and b["saved"].get("saved") == "inserted"
    and a305_of(61) == "", f"st={st} aaa305='{a305_of(61)}'")

# ── WX 白名单零误伤面(大写键折叠·两跑恒真) ──
st, b = post({"aa97": {"aae001": AE001, "aac001": K9+71, "aaa970": K9+71,
                       "atc900": K9+72, "AAA305": "7777"}})
rec("WX 大写键 AAA305 → 白名单折叠放行+落库 7777(零误伤)",
    st == 200 and isinstance(b.get("saved"), dict) and b["saved"].get("saved") == "inserted"
    and nnum(a305_of(71)) == "7777", f"st={st} aaa305={a305_of(71)}")

# ── S9 清场 ──
sql(f"DELETE FROM aa97 WHERE aae001={AE001} AND aaa970>{K9}")
rec("S9 aa97 域清零", dom() == "0", f"count={dom()}")

print(f"== probe_l43_whitelist {RUN} [{PHASE}] · PASS {NP} / FAIL {NF} ==")
sys.exit(0 if NF == 0 else 1)
