#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe407.py — 单407 unitagr 协议族写腿 API/DB 层实弹(BASE 可指本地/.70·PGMODE=local|ssh70).

断言面:
  S0 前置: 夹具键域空闲+发号器四序列快照(atb900/atb910/atb930/atb903)
  FIX 夹具: ab01 一级单位 990070100(parentid=45零根·自足制) + tb90 tdac 过滤五变体
            990070001-5(显式键·9.9e7 带·bae_void/atb90r/atb90p/aae100 各态)
  A  served /js/pages/unitagr.js 静态 verbatim: 件1 绑定三行/件2 四文案+HQL 条件/件3
     文案模板/件4 confirm+前置门/件5 三条件 __fx/件6 三段门文案/预置四件
  B  新签腿(件1+件3 硬项): POST REQ-tdaa_cont-Save → appCode=1 → tb90 行
     aab001/aab004/aab00a 三件落库非空且==夹具单位(验收硬项①) + tb91.atb913 文案
     verbatim(件3 硬项) + tb93 零(暂存腿不建批次)
  C  提交腿(件4 服务端形): POST REQ-tdaa_cont-Commit → atb90r='2'+atb903 非空
     +tb93 恰一行(commitAgreement 服务端自动建·214 采认)
     C6 单日志行断言按自产键 atb910 收口(count(atb910)==1+atb912='2'+atb91z==atb900
     +atb911 保真)——atb91z 是多态关联列(旧行合法携带 1e7 带他源键值·run3 实锚:
     count(atb91z)=2 撞 11-26 时代孤儿行)禁按其计数/删除
  D  件2 门判定集语义: tb90Store __fx[atb90r!=5+atb904+aab001] totalCount>=1 首行
     r='1'(门必拒) + atb900<>自身排除后 totalCount=0(编辑腿放行)
  E  件5 tdac 候选过滤语义: 主通道(store=tb90Store+bae_void=0+三条件 __fx)服务集
     含控制行 990070004·不含 作废5/暂停(r3p0)/无效(aae100=0)/void 五变体之四
  S9 清场: tb93/tb90 按 aab001 夹具域+显式夹具键精确删·tb91 按 bae011='probe407'
     标脏列+atb913 夹具文案前缀双保险删(**禁按 atb91z 删**——多态关联列, run2 FIX/run3 S9
     之误删课: 撞掉 11-26 时代孤儿行 atb91z=10000002/3/4 三行)·ab01 夹具删·
     aae019='probe407' 残=0·发号器 delta 分记如实(atb900+atb910+atb930+atb903 各 1)

恒行: 夹具显式键 9.9e7 带用毕即清·SQL 夹具零耗号·run log 禁覆盖(tee 绝对路径·废跑保留)
用法: probe407.py [BASE] [RUN] [PGMODE=local|ssh70]
"""
import json
import shlex
import subprocess
import sys
import urllib.parse
import urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单585 改④ 登录腿(凭据 env RCPQ575_PW fail-fast 零落盘)
bauth.burllib(BASE)  # 单585 改④: cookie-jar opener 登录(既有 urlopen 调用形零变)
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "vodserver@172.16.0.70"]

fails, cap_atb900s, cap_atb910s = [], [], []   # 捕获的落库键/日志号(S9+commit 复用)
npass = 0


def sql(q):
    if PGMODE == "ssh70":
        # 远端整命令须单 argv + shlex.quote——ssh 拆词多 argv 全批静默零执行(405 run70-1 课)
        args = SSH + ["PGPASSWORD=rcpq_dev psql -h localhost -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        args = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(args, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:90], (r.stderr or "").strip().splitlines()[:1])
    return (r.stdout or "").strip()


def post(code, body):
    req = urllib.request.Request(f"{BASE}/interaction/{urllib.parse.quote(code)}",
                                 data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def iqry(code, params):
    from urllib.parse import urlencode
    u = f"{BASE}/interaction/{urllib.parse.quote(code)}?" + urlencode(params)
    with urllib.request.urlopen(u, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def chk(name, cond, detail=""):
    global npass
    print(("✅ " if cond else "❌ ") + name + (f"  [{detail}]" if detail and not cond else ""))
    if cond:
        npass += 1
    else:
        fails.append(name)


# 带根单位键(1e7 段外·9.9e7 夹具带)
U = {"aab001": 990070100, "aab004": "407探针单位甲", "aab00a": "407A"}
ROOT = "0" * 45
MARK = "probe407"
B13PFX = f"{U['aab004']}于"   # atb913 文案前缀(tb91 清场第二保险: commit merge 会把
                              # 载荷外列置 NULL, 标脏列可能丢; atb913 两腿载荷恒带=恒在)
FX90 = [990070001, 990070002, 990070003, 990070004, 990070005]
SQ = ["seq_tb90_atb900", "seq_tb91_atb910", "seq_tb93_atb930", "seq_tb90_atb903"]

# ---- S0 前置: 键域空闲 + 发号器快照 ----
chk("S0 夹具 tb90 键域空闲", all(sql(f"SELECT COUNT(1) FROM tb90 WHERE atb900={k}") == "0" for k in FX90))
pre = {s: sql(f"SELECT last_value FROM {s}") for s in SQ}
chk("S0 发号器快照可读", all(v.isdigit() for v in pre.values()), str(pre))

# FIX: 重入自清(批始重入兜底·315 课)——tb91 按 标脏列+atb913 前缀 双保险清(禁按 atb91z:
# 多态关联列撞前在行·run2 FIX 误删课), tb90/tb93 按夹具单位域(本批自建)
sql(f"DELETE FROM tb93 WHERE aab001={U['aab001']}")
sql(f"DELETE FROM tb91 WHERE bae011='{MARK}' OR atb913 LIKE '{B13PFX}%'")
sql(f"DELETE FROM tb90 WHERE aab001={U['aab001']}")
sql(f"DELETE FROM tb90 WHERE atb900 IN ({','.join(map(str, FX90))})")
sql(f"DELETE FROM ab01 WHERE aab001={U['aab001']}")
sql(f"INSERT INTO ab01 (aab001, aab004, aab00a, aab00e, parentid) VALUES "
    f"({U['aab001']}, '{U['aab004']}', '{U['aab00a']}', '10', '{ROOT}')")
# tb90 tdac 过滤五变体(atb900, r, p, aae100, void): 1=作废(r5) 2=暂停(r3p0·件6门3不可达态)
# 3=无效(aae100=0) 4=控制(r1p1a1·须在服务集) 5=void(bae_void=1·339 隐藏面)
sql(f"INSERT INTO tb90 (atb900, aab001, bae_void, atb90r, atb90p, aae100, aab004, aae019) VALUES "
    f"(990070001, {U['aab001']}, 0, '5', '1', '1', 'X1', '{MARK}'),"
    f"(990070002, {U['aab001']}, 0, '3', '0', '1', 'X2', '{MARK}'),"
    f"(990070003, {U['aab001']}, 0, '3', '1', '0', 'X3', '{MARK}'),"
    f"(990070004, {U['aab001']}, 0, '1', '1', '1', 'X4', '{MARK}'),"
    f"(990070005, {U['aab001']}, 1, '3', '1', '1', 'X5', '{MARK}')")
chk("FIX 五变体落库", sql(f"SELECT COUNT(1) FROM tb90 WHERE aae019='{MARK}' AND atb900 IN ({','.join(map(str, FX90))})") == "5")

# ---- A served 静态 verbatim ----
txt = urllib.request.urlopen(f"{BASE}/js/pages/unitagr.js", timeout=20).read().decode("utf-8")
A_SETS = [
    ("A1 件1 绑定三行", ["tb90.aab001 = st.tdaa.ab.sel.aab001", "tb90.aab004 = st.tdaa.ab.sel.aab004",
                          "tb90.aab00a = st.tdaa.ab.sel.aab00a"]),
    ("A2 件2 四分支文案", ["当前单位下已经存在【${a}】的派遣协议,状态为【暂存】!",
                          "当前单位下已经存在【${a}】的派遣协议,状态为【提交审核】!",
                          "当前单位下已经存在【${a}】的有效的派遣协议!",
                          "当前单位下已经存在【${a}】的派遣协议,状态为【审核不通过（打回）】!"]),
    ("A3 件2 HQL 条件", ['{ c: "atb90r", o: "ne", v: "5" }', '{ c: "atb904", o: "eq", v: String(atb904) }',
                         '{ c: "aab001", o: "eq", v: String(aab001) }', '{ c: "atb900", o: "ne", v: String(selfAtb900) }']),
    ("A4 件3 文案模板", ["于${st.tdaa.form.atb905 || \"\"}签订派遣协议，协议类别为【", "】，请审核"]),
    ("A5 件4 confirm+前置门", ["是否确定《提交到审核》？", "请先保存协议信息，再进行提交操作。"]),
    ("A6 件5 三条件 __fx", ['{ c: "atb90r", o: "ne", v: "5" }, { c: "atb90p", o: "ne", v: "0" }, { c: "aae100", o: "eq", v: "1" }']),
    ("A7 件6 三段门文案", ["该单位派遣协议信息协议类型为暂存，不能进行变更。",
                          "该单位派遣协议信息已经提交待审核，不能进行变更。",
                          "该单位派遣协议续签提交审核中，不能进行变更。"]),
    ("A8 预置四件+单位门", ["st.tdaa.form.atb90p = \"1\"", "st.tdaa.form.aae100 = \"0\"",
                            "st.tdaa.form.atb90t = \"1\"", "st.tdaa.form.atb90r = \"1\"",
                            "请先选择单位基本信息!"]),
]
for label, needles in A_SETS:
    miss = [n for n in needles if n not in txt]
    chk(label, not miss, f"miss={miss}")

# ---- B 新签腿(件1+件3) ----
b13 = f"{U['aab004']}于2099-01-01签订派遣协议，协议类别为【派遣】，请审核"
body = {
    # atb904 域值=01(AA10 ATB904 码域 01-05·"01-派遣"·ui407 run2 课: 域外 "1" 文案回落码值)
    "tb90": {"atb904": "01", "atb905": "2099-01-01", "atb906": "2099-01-01",
             "atb90p": "1", "aae100": "0", "atb90t": "1", "atb90r": "1",
             "aab001": U["aab001"], "aab004": U["aab004"], "aab00a": U["aab00a"]},
    "tb91": {"atb911": "11", "atb912": "2", "atb913": b13, "aae036": "2099-01-01T00:00:00",
             "bae011": MARK, "bae017": MARK, "bae019": MARK, "bae020": MARK, "bae022": MARK},
    "aae011": MARK,
}
try:
    r = post("REQ-tdaa_cont-Save", body)
    # 回包形={interaction, saved:{atb900, atb910}}(run1 实锚·非平铺 appCode 面)
    atb900 = (r.get("saved") or {}).get("atb900")
    cap_atb900s.append(atb900)
    cap_atb910s.append((r.get("saved") or {}).get("atb910"))
    chk("B1 暂存回包 saved.atb900/atb910", bool(atb900) and bool(cap_atb910s[-1]), str(r)[:120])
    row = sql(f"SELECT aab001, aab004, aab00a, atb90r, atb90t, atb90p FROM tb90 WHERE atb900={atb900}")
    chk("B2 tb90 三件落库非空(硬项①)", all(x not in ("", None, "|", "||") for x in row.split("|")[:3]),
        f"row={row}")
    chk("B3 三件==夹具单位", row.startswith(f"{U['aab001']}|{U['aab004']}|{U['aab00a']}|"), f"row={row}")
    chk("B4 状态预置 r=1/t=1/p=1", row.endswith("|1|1|1"), f"row={row}")
    t91 = sql(f"SELECT atb913, atb91z FROM tb91 WHERE atb91z={atb900} ORDER BY atb910 DESC LIMIT 1")
    chk("B5 tb91.atb913 文案 verbatim(硬项②)", t91.split("|")[0] == b13, f"got={t91[:120]}")
    chk("B6 暂存腿 tb93 零", sql(f"SELECT COUNT(1) FROM tb93 WHERE atb900={atb900}") == "0")
except Exception as e:
    chk("B 暂存腿异常", False, repr(e)[:200])

# ---- D 件2 门判定集语义(须在提交腿前: 暂存行 r='1' 判四分支首支) ----
if cap_atb900s:
    atb900 = cap_atb900s[0]
    try:
        fx = json.dumps([{"c": "atb90r", "o": "ne", "v": "5"}, {"c": "atb904", "o": "eq", "v": "01"},
                         {"c": "aab001", "o": "eq", "v": str(U["aab001"])}])
        r = iqry("REQ-tdaa_cont-tb90Store-Q", {"store": "tb90Store", "page": "1", "pageSize": "5", "__fx": fx})
        rows = r.get("rows") or []
        chk("D1 判定集含暂存重(first)行", (r.get("totalCount") or 0) >= 1
            and any(str(x.get("atb900")) == str(atb900) for x in rows), f"tc={r.get('totalCount')}")
        chk("D2 首行 atb90r='1'(门分支→暂存文案)", rows and str(rows[0].get("atb90r")) == "1",
            f"r0={rows[0].get('atb90r') if rows else None}")
        fx2 = json.dumps([{"c": "atb90r", "o": "ne", "v": "5"}, {"c": "atb904", "o": "eq", "v": "01"},
                          {"c": "aab001", "o": "eq", "v": str(U["aab001"])},
                          {"c": "atb900", "o": "ne", "v": str(atb900)}])
        r2 = iqry("REQ-tdaa_cont-tb90Store-Q", {"store": "tb90Store", "page": "1", "pageSize": "5", "__fx": fx2})
        chk("D3 排自身后判定集空(编辑腿放行)", (r2.get("totalCount") or 0) == 0, f"tc={r2.get('totalCount')}")
    except Exception as e:
        chk("D 门判定集异常", False, repr(e)[:200])

# ---- C 提交腿(件4 服务端形) ----
if cap_atb900s:
    atb900 = cap_atb900s[0]
    try:
        r = post("REQ-tdaa_cont-Commit", {"tb90": {"atb900": atb900, "atb904": "01",
                                                   "aab001": U["aab001"], "aab004": U["aab004"],
                                                   "aab00a": U["aab00a"],
                                                   # atb910 必带(UI 全行 sel 同形): 薄载荷 merge 会把
                                                   # 载荷外列置 NULL(手工复现实锚 tb90.atb910 被清)
                                                   "atb910": cap_atb910s[0]},
                                          # tb91 复用暂存回包日志号(旧端同形=同一行 atb912 1→2·run2 课:
                                          # 缺 atb910 则服务端 persist 第二行, atb910 delta 翻 2);
                                          # 全行形=UI operBae() 同构(bae011-22 随载荷走 merge 不丢)
                                          "tb91": {"atb910": cap_atb910s[0], "atb911": "11",
                                                   "atb912": "2", "atb91z": atb900, "atb913": b13,
                                                   "aae036": "2099-01-01T00:00:00",
                                                   "bae011": MARK, "bae017": MARK, "bae019": MARK,
                                                   "bae020": MARK, "bae022": MARK},
                                          "aae011": MARK})
        # 回包形={interaction, committed:{atb900, atb903, tb93Created}}(run2 实锚·嵌套 committed)
        cm = r.get("committed") or {}
        chk("C1 提交回包 committed.atb903+tb93Created", bool(cm.get("atb903")) and cm.get("tb93Created") is True, str(r)[:120])
        chk("C2 atb90r='2'", sql(f"SELECT atb90r FROM tb90 WHERE atb900={atb900}") == "2")
        chk("C3 atb903 非空(协议编号生成)", sql(f"SELECT COALESCE(atb903,'') FROM tb90 WHERE atb900={atb900}") != "")
        chk("C4 tb93 恰一行(服务端自动建·214)", sql(f"SELECT COUNT(1) FROM tb93 WHERE atb900={atb900}") == "1")
        if sql(f"SELECT COUNT(1) FROM tb93 WHERE atb900={atb900}") == "1":
            chk("C5 tb93.aab001 绑夹具单位", sql(f"SELECT aab001 FROM tb93 WHERE atb900={atb900}") == str(U["aab001"]))
        # C6 按自产键 atb910 收口(禁按 atb91z 计数: 多态关联列, run3 撞 11-26 孤儿行 count=2 课)
        c6row = sql(f"SELECT COUNT(1), MIN(atb912), MIN(atb91z), MIN(atb911) FROM tb91 WHERE atb910={cap_atb910s[0]}")
        c6p = c6row.split("|")
        chk("C6 tb91 单日志行(按 atb910 自产键: 恰一行+atb912 翻 2+atb91z 绑本协议+atb911 保真)",
            c6p[0] == "1" and c6p[1] == "2" and c6p[2] == str(atb900) and c6p[3] == "11", f"row={c6row}")
    except Exception as e:
        chk("C 提交腿异常", False, repr(e)[:200])

# ---- E 件5 tdac 候选过滤语义(五点单行探针·防大表分页假绿: 每变体=键等值+三条件, 点查定谳) ----
BASE3 = [{"c": "atb90r", "o": "ne", "v": "5"}, {"c": "atb90p", "o": "ne", "v": "0"},
         {"c": "aae100", "o": "eq", "v": "1"}]
try:
    e_variants = [("990070001", "作废 r=5 排除", "0"), ("990070002", "暂停 r3p0 排除(件6门3不可达态)", "0"),
                  ("990070003", "无效 aae100=0 排除", "0"), ("990070004", "控制行 r1p1a1 服务", "1"),
                  ("990070005", "void bae_void=1 排除(339)", "0")]
    for k, label, want in e_variants:
        fx = json.dumps(BASE3 + [{"c": "atb900", "o": "eq", "v": k}])
        r = iqry("REQ-tdac_cont-tb90Store-Q", {"store": "tb90Store", "bae_void": "0", "page": "1",
                                               "pageSize": "5", "__fx": fx})
        chk(f"E.{k} {label}", str(r.get("totalCount")) == want, f"tc={r.get('totalCount')} want={want}")
except Exception as e:
    chk("E 过滤语义异常", False, repr(e)[:200])

# ---- S9 清场(夹具单位域+显式键·317 课 SWEEP=断言面机械一致) ----
# tb91 删法=标脏列 OR atb913 前缀(禁 atb91z: run3 S9 误删课——多态关联列撞 11-26 孤儿行)
band = ",".join(str(x) for x in FX90)
sql(f"DELETE FROM tb93 WHERE aab001={U['aab001']} OR atb900 IN ({band})")
sql(f"DELETE FROM tb91 WHERE bae011='{MARK}' OR atb913 LIKE '{B13PFX}%'")
sql(f"DELETE FROM tb90 WHERE aab001={U['aab001']} OR atb900 IN ({band})")
sql(f"DELETE FROM ab01 WHERE aab001={U['aab001']}")
res90 = sql(f"SELECT COUNT(1) FROM tb90 WHERE aab001={U['aab001']}")
res91 = sql(f"SELECT COUNT(1) FROM tb91 WHERE bae011='{MARK}' OR atb913 LIKE '{B13PFX}%'")
resu = sql(f"SELECT COUNT(1) FROM ab01 WHERE aab001={U['aab001']}")
chk("S9 清场 tb90 残=0(含五变体+API 行)", res90 == "0", f"res={res90}")
chk("S9 清场 tb91 残=0", res91 == "0", f"res={res91}")
chk("S9 清场 ab01 夹具残=0", resu == "0", f"res={resu}")
post_seq = {s: sql(f"SELECT last_value FROM {s}") for s in SQ}
delta = {s: int(post_seq[s]) - int(pre[s]) for s in SQ}
print(f"S9 发号器 delta 分记(如实): {delta} (B/C 腿预期 atb900+1/atb910+1/atb930+1/atb903+1·夹具零耗)")
chk("S9 发号器 delta=B/C 腿实耗(atb900/atb910/atb930/atb903 各 1)",
    delta.get("seq_tb90_atb900") == (1 if cap_atb900s else 0) and delta.get("seq_tb91_atb910") == (1 if cap_atb900s else 0)
    and delta.get("seq_tb93_atb930") == (1 if cap_atb900s else 0)
    and delta.get("seq_tb90_atb903") == (1 if cap_atb900s else 0), str(delta))

print(f"\n== probe407 {RUN} @ {BASE}: PASS={npass} FAIL={len(fails)} ==")
if fails:
    for f in fails:
        print("  ❌", f)
    sys.exit(1)
