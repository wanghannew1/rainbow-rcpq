# -*- coding: utf-8 -*-
"""单305 实弹探针(T1 I023 P3 df 明细域+弹窗+4 写键整腿·读面+写面·API 级)。
夹具形制: 全经前端同款 API 写入(恒行·零直写业务表), 键全 1e7 域(seq 抬段后 SEQ_AA80/81 配号)
  aa80 夹具甲: aaa801='UAT_305模板' aaa802='0' (W1 经 REQ-tddf_dialog_addAa80-U SERVICE)
  aa80 夹具乙: aaa801='UAT_305默认' aaa802='1' (W3 切换支实弹·触发清其余默认→外科回迁 1034)
  aa81 夹具:   aaa800=<甲> aaa902='UAT_305细项甲'→乙 (W4 insert/W6 update/W7 delete)
守恒锚: 通用模板（勿删）aaa800=1034 全表唯一 aaa802='1'(2026-12-10 批始拍·W3 后外科回迁复验)
门腿(读): W5 aa90 关联门 497=14>0 拦/1034=0 不拦 双支; W2 弹窗重名门 UAT 名 count>0;
  aaa902 重名门 count>0。S0 批始重入自清(1e7 键域·251 恒行)+S9 终清 SWEEP 全零+seq 地板只进不退。
"""
import datetime
import json
import subprocess
import urllib.parse
import urllib.request

BASE = "http://localhost:8080"
OPR = "jiaq"
DEF_TMPL = 1034          # 通用模板（勿删）·全表唯一 aaa802='1'
GATE_TMPL = 497          # 有 AA90 关联(14 行)·删除门拦支实证模板

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        return "PGERR: " + r.stderr.strip()[:200]
    return r.stdout.strip()

def post(path, body):
    req = urllib.request.Request(BASE + path, method="POST",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:400]

def get(path, params=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    try:
        with urllib.request.urlopen(url, timeout=120) as r:
            return 200, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:400]

def sec(tag, val):
    print(f"[{tag}] {json.dumps(val, ensure_ascii=False)[:700]}")

def as_int(v):
    try:
        return int(str(v).strip())
    except (ValueError, TypeError):
        return None

def check(tag, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} :: {detail}")
    return (tag, ok, detail)  # run1 自勘: 返回 bool 致汇总行解包 TypeError(腿面全真·形制修)

results = []

# ══ S0 批始重入兜底自清(1e7 键域·251 恒行·禁业务值匹配) ══
for tbl, pk in (("aa80", "aaa800"), ("aa81", "aaa810")):
    r = psql(f"DELETE FROM {tbl} WHERE {pk} > 10000000")
    print(f"[S0] {tbl} >1e7 清: {r}")

BASELINE = {
    "def_row": psql(f"SELECT aaa801||'|'||aaa802 FROM aa80 WHERE aaa800={DEF_TMPL}"),
    "aa80_n": psql("SELECT count(*) FROM aa80"),
    "aa81_n": psql("SELECT count(*) FROM aa81"),
    "seq80": psql("SELECT last_value FROM seq_aa80_aaa800"),
    "seq81": psql("SELECT last_value FROM seq_aa81_aaa810"),
}
sec("BASELINE", BASELINE)

# ══ R 面(读·六腿) ══
# R1 主面查询(默认候选序 aa80Store_L·sort aaa802 desc=305 勘正后)
st, r1 = get("/interaction/REQ-tddf_cont-Q", {"sort": "aaa802", "order": "desc",
    "page": "1", "pageSize": "5"})
r1rows = r1.get("rows", [])
results.append(check("R1 主面候选序+sort", st == 200 and r1.get("store") == "aa80Store_L"
    and r1rows and str(r1rows[0].get("aaa802")) == "1",
    f"store={r1.get('store')} first.aaa802={r1rows[0].get('aaa802') if r1rows else '-'}"
    f" first.aaa801={r1rows[0].get('aaa801') if r1rows else '-'} total={r1.get('totalCount')}"))

# R2 明细查询(aa81Store 显式传·sort aaa901 asc·aae036 形制取样)
st, r2 = get("/interaction/REQ-tddf_cont-Q", {"store": "aa81Store",
    "aaa800": str(DEF_TMPL), "sort": "aaa901", "order": "asc", "page": "1", "pageSize": "3"})
r2rows = r2.get("rows", [])
aae036_fmt = r2rows[0].get("aae036") if r2rows else None
results.append(check("R2 明细显式传+排序", st == 200 and r2.get("table") == "AA81"
    and isinstance(r2rows, list),
    f"table={r2.get('table')} total={r2.get('totalCount')} aae036样本={aae036_fmt!r}"))

# R3 hc 列族面(store pin tc93Store_grid·7 列在行键)
st, r3 = get("/interaction/REQ-271a67cf883f44e9977fdb56562f1b25",
             {"store": "tc93Store_grid", "sort": "aae036", "order": "desc",
              "page": "1", "pageSize": "1"})
r3keys = set(r3.get("rows", [{}])[0].keys()) if r3.get("rows") else set()
hc7 = ["aac003", "atb931", "atc931", "aae002", "atc937", "atc93z1", "atc93c"]
results.append(check("R3 hc pin+7 列", st == 200 and r3.get("store") == "tc93Store_grid"
    and all(c in r3keys for c in hc7),
    f"store={r3.get('store')} 缺列={[c for c in hc7 if c not in r3keys]} cols_n={len(r3.get('cols', []))}"))

# R4 hff 列族面(候选序 v_tc90_tb91Store_L·__fx 固定过滤·32 列在行键)
st, r4 = get("/interaction/REQ-6f9ea6c45f0c4375ae983c5dfe3afa6a",
             {"sort": "aae036", "order": "desc", "page": "1", "pageSize": "1",
              "__fx": json.dumps([{"c": "atb911", "o": "in", "v": "20,21,23,25,26,27"}])})
r4keys = set(r4.get("rows", [{}])[0].keys()) if r4.get("rows") else set()
hff32 = ["atb911", "atb912", "aac002", "aac003", "aac012", "aac009", "atb931", "aaa031", "zynum",
         "jynum", "atc905", "atc90c", "atc90d", "aaa201", "aaa101", "aaa301", "aaa501", "aaa121",
         "atb90s", "aaa303", "aaa601", "aaa111", "aaa302", "atc90l", "atb913", "aae013",
         "aae019", "aae020", "aae036", "bae019", "bae020", "bae036"]
results.append(check("R4 hff 32 列+__fx", st == 200 and all(c in r4keys for c in hff32),
    f"缺列={[c for c in hff32 if c not in r4keys]} store={r4.get('store')} total={r4.get('totalCount')}"))

# R5 删除关联门双支(aa90Store: 497=14>0 拦 / 1034=0 不拦)
st, g497 = get("/interaction/REQ-tdda_dialog_mod-aa90Store-Q",
               {"store": "aa90Store", "aaa800": str(GATE_TMPL), "page": "1", "pageSize": "1"})
st2, g1034 = get("/interaction/REQ-tdda_dialog_mod-aa90Store-Q",
                 {"store": "aa90Store", "aaa800": str(DEF_TMPL), "page": "1", "pageSize": "1"})
results.append(check("R5 AA90 关联门双支", st == 200 and g497.get("totalCount") == 14
    and g1034.get("totalCount") == 0,
    f"497→{g497.get('totalCount')}(>0 门拦) 1034→{g1034.get('totalCount')}(=0 门放)"))

# R6 弹窗重名门读(通用模板名 count=1>0→门拦支)
st, r6 = get("/interaction/REQ-tddf_dialog_addAa80-Q",
             {"store": "aa80Store", "aaa801": "通用模板（勿删）", "page": "1", "pageSize": "1"})
results.append(check("R6 弹窗重名门(拦支)", st == 200 and r6.get("totalCount") == 1,
    f"store={r6.get('store')} totalCount={r6.get('totalCount')}"))

NOW = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ══ W 面(写·夹具后置于 R 面) ══
# W1 弹窗保存·模板甲(aaa802='0' 平支·持久化验证; 回包=doSaveAa80 键值直返 aaa800)
w1row = {"aaa801": "UAT_305模板", "aaa802": "0", "aae013": "305批夹具",
         "aae019": OPR, "aae020": OPR + "机构", "aae036": NOW}
st, w1 = post("/interaction/REQ-tddf_dialog_addAa80-U", {"aa80": w1row, "aae011": OPR})
k80 = as_int(w1.get("doSaveAa80")) if isinstance(w1, dict) else None
if k80 is None:  # 回包未携键时按 1e7 键域+夹具名反查(仅定位夹具键·清场仍键域)
    k80 = as_int(psql("SELECT max(aaa800) FROM aa80 WHERE aaa800>10000000"))
ok_w1 = st == 200 and k80 and k80 > 10000000 \
    and psql(f"SELECT aaa801||'|'||aaa802 FROM aa80 WHERE aaa800={k80}") == "UAT_305模板|0"
results.append(check("W1 模板甲插入(SERVICE {aa80})", ok_w1,
    f"st={st} resp={json.dumps(w1, ensure_ascii=False)[:160]} pg={psql(f'SELECT aaa801 FROM aa80 WHERE aaa800={k80}')}"))

# W2 弹窗重名门·放行支读(UAT 名 count=1>0→前端门会拦·不再插二行)
st, w2 = get("/interaction/REQ-tddf_dialog_addAa80-Q",
             {"store": "aa80Store", "aaa801": "UAT_305模板", "page": "1", "pageSize": "1"})
results.append(check("W2 弹窗重名门(UAT 拦支)", st == 200 and w2.get("totalCount") == 1,
    f"totalCount={w2.get('totalCount')}"))

# W3 切换支实弹·模板乙(aaa802='1'→清其余默认·外科回迁)
w3row = {"aaa801": "UAT_305默认", "aaa802": "1", "aae013": "305批夹具-切换支",
         "aae019": OPR, "aae020": OPR + "机构", "aae036": NOW}
st, w3 = post("/interaction/REQ-tddf_dialog_addAa80-U", {"aa80": w3row, "aae011": OPR})
k80b = as_int(w3.get("doSaveAa80")) if isinstance(w3, dict) else None
if k80b is None:
    k80b = as_int(psql("SELECT max(aaa800) FROM aa80 WHERE aaa800>10000000 AND aaa800<>%d" % (k80 or 0)))
flipped = psql(f"SELECT aaa802 FROM aa80 WHERE aaa800={DEF_TMPL}")
results.append(check("W3 切换支(清其余默认)", st == 200 and k80b and k80b > 10000000
    and psql(f"SELECT aaa802 FROM aa80 WHERE aaa800={k80b}") == "1" and flipped == "0",
    f"乙.k={k80b} aaa802=1✓ 通用模板(1034).aaa802={flipped}(切换支清'0'实证)"))
rest = psql(f"UPDATE aa80 SET aaa802='1' WHERE aaa800={DEF_TMPL}")
rest_back = psql(f"SELECT aaa802 FROM aa80 WHERE aaa800={DEF_TMPL}")
results.append(check("W3b 外科回迁 1034", rest_back == "1",
    f"update={rest} 回迁后 aaa802={rest_back}(守恒复验)"))

# W4 明细插入(aaa800=甲·AA90 克隆=0 支·持久化验证; 回包=doSaveAa81 {saved,cloned})
w4row = {"__state": "new", "aaa800": k80, "aaa901": "05", "aaa902": "UAT_305细项甲",
         "acb208": "0", "aae019": OPR, "aae020": OPR + "机构", "aae036": NOW}
st, w4 = post("/interaction/REQ-tddf_cont-U", {"rows": [w4row], "aae011": OPR})
w4r = (w4.get("doSaveAa81") or {}) if isinstance(w4, dict) else {}
k81 = as_int(psql(f"SELECT max(aaa810) FROM aa81 WHERE aaa800={k80} AND aaa800>10000000"))
results.append(check("W4 明细插入+克隆0", st == 200 and w4r.get("saved") == 1
    and w4r.get("cloned") == 0 and k81 and k81 > 10000000,
    f"st={st} resp={json.dumps(w4, ensure_ascii=False)[:160]} pg.aaa810={k81}"))

# W5 aaa902 重名门·拦支读(同甲名 count>0→前端门会拦)
st, w5 = get("/interaction/REQ-tddf_cont-Q", {"store": "aa81Store", "aaa800": str(k80),
    "aaa902": "UAT_305细项甲", "page": "1", "pageSize": "50"})
results.append(check("W5 细项重名门(拦支)", st == 200 and w5.get("totalCount") == 1,
    f"totalCount={w5.get('totalCount')}"))

# W6 明细修改(modified·aaa902 甲→乙·持久化验证; doSaveAa81 非空 aaa810→merge 支)
if k81:
    w6row = {"__state": "modified", "aaa810": k81, "aaa800": k80, "aaa901": "05",
             "aaa902": "UAT_305细项乙", "acb208": "1", "aae019": OPR,
             "aae020": OPR + "机构", "aae036": NOW}
    st, w6 = post("/interaction/REQ-tddf_cont-U", {"rows": [w6row], "aae011": OPR})
    pg6 = psql(f"SELECT aaa902||'|'||acb208 FROM aa81 WHERE aaa810={k81}")
    results.append(check("W6 明细修改(持久化)", st == 200 and pg6 == "UAT_305细项乙|1",
        f"st={st} pg={pg6}"))
else:
    results.append(check("W6 明细修改(持久化)", False, "k81 缺失(W4 未落行)·跳过"))

# W7 明细删除(update 通道 __state:deleted·持久化验证)
if k81:
    st, w7 = post("/interaction/REQ-ca7139469c57400aa99fc390fb578490",
                  {"store": "aa81Store", "rows": [{"__state": "deleted", "aaa810": k81}],
                   "aae011": OPR})
    pg7 = psql(f"SELECT count(*) FROM aa81 WHERE aaa810={k81}")
    results.append(check("W7 明细删除(持久化)", st == 200 and w7.get("deleted") == 1 and pg7 == "0",
        f"st={st} resp={json.dumps(w7, ensure_ascii=False)[:160]} pg残留={pg7}"))
else:
    results.append(check("W7 明细删除(持久化)", False, "k81 缺失(W4 未落行)·跳过"))

# ══ S9 终清+SWEEP 全零+守恒(键域删·不倚 W 腿成败) ══
d80 = psql("DELETE FROM aa80 WHERE aaa800>10000000")
d81 = psql("DELETE FROM aa81 WHERE aaa800>10000000")
sweep80 = psql("SELECT count(*) FROM aa80 WHERE aaa800>10000000")
sweep81 = psql("SELECT count(*) FROM aa81 WHERE aaa800>10000000 OR aaa810>10000000")
seq80 = psql("SELECT last_value FROM seq_aa80_aaa800")
seq81 = psql("SELECT last_value FROM seq_aa81_aaa810")
def_row = psql(f"SELECT aaa801||'|'||aaa802 FROM aa80 WHERE aaa800={DEF_TMPL}")
aa80_n = psql("SELECT count(*) FROM aa80")
aa81_n = psql("SELECT count(*) FROM aa81")
results.append(check("SWEEP 全零", sweep80 == "0" and sweep81 == "0",
    f"aa80>1e7={sweep80} aa81>1e7={sweep81} (清模板{d80}/清明细{d81})"))
results.append(check("守恒(通用模板+行数+seq 地板)", def_row == "通用模板（勿删）|1"
    and aa80_n == BASELINE["aa80_n"] and aa81_n == BASELINE["aa81_n"]
    and int(seq80) >= int(BASELINE["seq80"]) and int(seq81) >= int(BASELINE["seq81"]),
    f"1034={def_row} aa80 {BASELINE['aa80_n']}→{aa80_n} aa81 {BASELINE['aa81_n']}→{aa81_n}"
    f" seq80 {BASELINE['seq80']}→{seq80} seq81 {BASELINE['seq81']}→{seq81}"))

fails = [t for t, ok, _ in results if not ok]
print(f"\n=== probe305 汇总: {len(results) - len(fails)}/{len(results)} PASS ===")
if fails:
    print("FAIL 腿: " + ", ".join(fails))
    raise SystemExit(1)
