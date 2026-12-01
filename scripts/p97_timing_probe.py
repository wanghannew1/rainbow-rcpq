#!/usr/bin/env python3
"""p97_timing_probe.py — 12 链关键操作新旧同数据响应时间对照采数 (桥单 20261201-097)。

两侧:
  新侧 http://localhost:8080  (Kotlin 工作台: GET /interaction/{REQ}=QueryExecutor 固定 10 行/页
       且自带 count(*) 全量计数; POST /proc/{PKG.过程}; POST /interaction/{REQ}=行编辑保存)
  旧侧 http://localhost:8090/rcpq (东软 Tomcat 本地场, 连 .60 生产镜像库; ria_pojo.do 查询通道,
       形状=scripts/replay/replay2.py; synCount=false)

口径(铁律): 旧侧一律只读 — 查询类操作两侧同形对照(同交互码+同过滤+同分页);
  写入类操作旧侧绝不调用, 旧侧侧值=同链页面装载查询腿(只读)复用查询类采样,
  新侧=写入腿真计时, 基线表比值列标"口径差"不参与标红。

方法: 每操作 1 次预热(不计) + 7 次计时取中位; 超时 30s; 失败记 N/A 不阻塞。
产出: work/p97_timings.txt (逐次原始计时) + docs/audit/性能基线.md (报告)。

用法: python3 scripts/p97_timing_probe.py [--check]   (--check=只跑预检不采数)
"""
import json
import os
import re
import statistics
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts", "replay"))
os.environ.setdefault("PAGE_ROOT", "http://localhost:8090/rcpq")
os.environ.setdefault("COOKIE", os.path.join(REPO, "work", "cj_legacy_local.txt"))
import replay2  # noqa: E402

NEW = "http://localhost:8080"
PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
RUNS = 7
TIMEOUT = 30
E = "com.neusoft.lemis.apps.entities.baseDB."
BAE = {"bae011": "jiaq", "bae017": "4101", "bae019": "贾悫",
       "bae020": "吉林省彩虹人才开发咨询服务有限公司", "bae022": "410100000000"}
W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
CK = "10X98765432"


def id_full(base17):
    return base17 + CK[sum(int(c) * w for c, w in zip(base17, W)) % 11]


def now_s():
    return datetime.now().isoformat(timespec="seconds")


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    return (r.stdout or "").strip()


def sql_exec(q):
    subprocess.run(["psql", PG, "-c", q], capture_output=True, text=True)


# ────────────────────────── HTTP 帮手 ──────────────────────────
def new_get(url, timeout=TIMEOUT):
    t0 = time.perf_counter()
    with urllib.request.urlopen(NEW + url, timeout=timeout) as r:
        body = r.read().decode("utf-8", "replace")
    return (time.perf_counter() - t0) * 1000.0, r.status, body


def new_post(path, body):
    path = urllib.parse.quote(path, safe="/")
    raw = json.dumps(body, ensure_ascii=False).encode()
    req = urllib.request.Request(NEW + path, data=raw, headers={"Content-Type": "application/json"})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return (time.perf_counter() - t0) * 1000.0, r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        try:
            b = e.read().decode("utf-8", "replace")
        except Exception:
            b = ""
        return (time.perf_counter() - t0) * 1000.0, e.code, b


def old_query_call(op):
    """旧侧一次查询; 会话失效自动重登重试一次。返回 (ms, status, body)。"""
    def once():
        t0 = time.perf_counter()
        st, txt = replay2.query(op["page"], op["store"], op["inter"], op["entity"],
                                op["cond"], 10)
        return (time.perf_counter() - t0) * 1000.0, st, txt
    ms, st, txt = once()
    if st != 200 or ("j_unieap" in txt[:2000] and "login" in txt[:2000].lower()):
        replay2.login("jiaq", "888888")
        ms, st, txt = once()
    return ms, st, txt


def old_rows(txt):
    """旧侧 DC 宽松解析: (行数, recordCount)。"""
    try:
        m = re.search(r"\{.*\}", txt, re.S)
        src = re.sub(r'([{,])\s*([A-Za-z_][A-Za-z0-9_]*)\s*:', r'\1"\2":', m.group(0))
        dc = json.loads(src)
        st0 = list(dc["body"]["dataStores"].values())[0]
        prim = st0.get("rowSet", {}).get("primary") or []
        return len(prim), st0.get("recordCount")
    except Exception:
        return None, None


def new_rows(body):
    try:
        j = json.loads(body)
        return len(j.get("rows") or []), j.get("totalCount")
    except Exception:
        return None, None


def app_code(body):
    try:
        j = json.loads(body)
        return j.get("appCode"), (j.get("errMsg") or "")[:80]
    except Exception:
        return None, ""


# ────────────────────────── 操作表 ──────────────────────────
# 查询类(两侧同形): 旧=ria_pojo 查询通道(cond+pageSize10+synCount=false),
# 新=GET /interaction/{REQ}?store=<store>&<等值过滤> (QueryExecutor 固定10行/页+count(*)全量)。
QUERY_OPS = [
    dict(chain="BC-01", op="导入线TC90网格装载", page="/lemis/pages/td/b/p/tdbp_cont.jsp",
         store="tc90Store_1", inter="REQ-b7236806cf384e49a25b9999a6ae0d07",
         entity=E + "T.TC90", cond="1=1", params={}),
    dict(chain="BC-02", op="员工暂存TC9E网格装载", page="/lemis/pages/td/b/a/tdba_cont.jsp",
         store="tc9eStore", inter="REQ-tdba_cont-tc90Store_new-Q",
         entity=E + "T.TC9E", cond="1=1", params={}),
    dict(chain="BC-03", op="市医保回盘网格装载(V_TC90_AB01_TB93)", page="/lemis/pages/td/c/ay/tdcay_cont.jsp",
         store="v_tc90_ab01_tb93Store_grid", new_store="v_tc90_ab01_tb93Store_grid",
         inter="REQ-43d227156e3a41e4821d47480b2f14ae",
         entity=E + "V.V_TC90_AB01_TB93", cond="1=1", params={}, new_oneshot=True),
    dict(chain="BC-04", op="bgcl变更弹窗tb90装载", page="/lemis/pages/td/a/e/tdae_dialog_bgcl.jsp",
         store="tb90Store", inter="REQ-tdae_dialog_bgcl-tb90Store-Q",
         entity=E + "T.TB90", cond="", params={}),
    dict(chain="BC-05", op="审核中枢V_TC90_TB91网格装载", page="/lemis/pages/td/b/f/tdbf_cont.jsp",
         store="v_tc90_tb91Store_L", inter="REQ-tdbf_cont-tb91Store-Q",
         entity=E + "V.V_TC90_TB91", cond="1=1", params={}),
    dict(chain="BC-06", op="基数批次AA97网格装载", page="/lemis/pages/td/c/q/tdcq_cont.jsp",
         store="aa97Store_1", inter="REQ-tdcq_cont-Query",
         entity=E + "A.AA97", cond="", params={}),
    dict(chain="BC-07", op="报盘人员TC90_YY网格装载", page="/lemis/pages/td/c/g/tdcg_cont.jsp",
         store="tc90_yyStore_grid", inter="REQ-0c4bfc721a8d47df9182fe6bdd4fb649",
         entity=E + "T.TC90_YY", cond="1=1", params={}),
    dict(chain="BC-08", op="TC93工资明细网格装载(回盘数据源)", page="/lemis/pages/td/h/c/tdhc_cont.jsp",
         store="tc93Store_grid", inter="REQ-271a67cf883f44e9977fdb56562f1b25",
         entity=E + "T.TC93", cond="", params={}),
    dict(chain="BC-09", op="结算单元V_AB01_TB90_TB93网格装载", page="/lemis/pages/td/d/d/tddd_cont.jsp",
         store="v_ab01_tb90_tb93Store_L", inter="REQ-tddd_cont-tb90Store-Q",
         entity=E + "V.V_AB01_TB90_TB93", cond="1=1", params={}),
    dict(chain="BC-10", op="工资账号TC90按身份证装载", page="/lemis/pages/td/d/ab/tddab_cont.jsp",
         store="tc90Store", inter="REQ-470083e72d86488fb7a69019c3361af1",
         entity=E + "T.TC90", cond="", params={}),
    dict(chain="BC-11", op="工资字典AA81网格装载", page="/lemis/pages/td/d/f/tddf_cont.jsp",
         store="aa81Store", inter="REQ-tddf_cont-Q",
         entity=E + "A.AA81", cond="1=1", params={}),
    dict(chain="BC-41", op="补退明细TC07网格装载", page="/lemis/pages/td/h/y/tdhy_cont.jsp",
         store="tc07Store_grid", inter="REQ-tdhy_cont-tc07Store-query",
         entity=E + "T.TC07", cond="1=1", params={}),
    dict(chain="BC-12", op="税收导入TC93_SS网格装载", page="/lemis/pages/td/c/i/tdci_cont.jsp",
         store="tc93_ssStore_grid", inter="REQ-ded70510b8e84115a679d404690e1805",
         entity=E + "T.TC93_SS", cond="1=1", params={}),
]

MK98 = "aaa981='1' AND aaa987=209901 AND aae011='jiaq' AND aaa985=3500"

# 写入类(仅新侧计时; 旧侧口径=同链查询腿只读复用)。
WRITE_OPS = [
    dict(chain="BC-01", op="员工终止导入校验", path="/proc/PKG_派遣批量导入.PRC_员工终止导入校验",
         body={"ace100": "209999999999", "aae011": "jiaq"}, label="无批次守卫路径"),
    dict(chain="BC-02", op="社保报增员工", path="/proc/PKG_保险人员增减.PRC_社保报增员工",
         body={"id": "20999999", "aae002": "209912", "aaa030": "999063",
               "aaa020": "22010299", "aae011": "jiaq"}, label="守卫路径(-1)"),
    dict(chain="BC-03", op="市医保异动回盘校验", path="/proc/PKG_保险人员增减.PRC_市医保异动回盘校验",
         body={"ace100": "209999999999", "aae002": "209912"}, label="无批次守卫路径"),
    dict(chain="BC-04", op="bgcl变更tb90保存(update通道)", kind="tb90_save",
         path="/interaction/REQ-tdae_dialog_bgcl-tb90Store-Save", label="夹具行全路径"),
    dict(chain="BC-05", op="暂存审核提交 doXinqCommit(1→3)", kind="xinq_commit",
         path="/interaction/REQ-tdbf__dialog_xinqcl-commit",
         label="夹具行全路径(每次计时前重建夹具)"),
    dict(chain="BC-06", op="社保缴费基数核对", path="/proc/PKG_缴费基数.PRC_社保缴费基数核对",
         body={"aae001": "2099", "aaa030": "9991", "aaa020": "209900000000"},
         label="夹具行全路径(隔离户头9991)"),
    dict(chain="BC-07", op="税务薪金报盘", path="/proc/PKG_税务接口.PRC_税务薪金报盘",
         body={"aaa030": "999001", "aae002": "209906", "aae011": "jiaq"},
         label="隔离户头999001全路径(清+重算幂等)"),
    dict(chain="BC-08", op="新个税回盘校验", path="/proc/PKG_税务接口.PRC_新个税回盘校验",
         body={"ace100": "209999999999"}, label="无批次守卫路径"),
    dict(chain="BC-09", op="提取上月工资", path="/proc/PKG_费用结算.PRC_提取上月工资",
         body={"atb930": "20990099", "atc931": "209912", "atc937": "1", "aae011": "jiaq"},
         label="空单元全链骨架路径"),
    dict(chain="BC-10", op="工资账号保存(update通道)", path="/interaction/REQ-08b24c93930d40c88de55e16ec4f24bc",
         body={"rows": [{"__state": "modified", "atc900": 20990101, "bbb001": "TEST-ACCT-002"}]},
         label="夹具行全路径(幂等重存)"),
    dict(chain="BC-11", op="工资区间AA98保存(update通道)", kind="aa98_save",
         path="/interaction/REQ-tdgg_cont-update", label="夹具行全路径(幂等重存)"),
    dict(chain="BC-41", op="保险补退明细", path="/proc/PKG_保险补退.PRC_保险补退明细",
         body={"aae002": "209912", "atc900": "209999999", "aae011": "jiaq"}, label="守卫路径(合同查无)"),
    dict(chain="BC-12", op="税收数据比对", path="/proc/PKG_税务税收导入.PRC_数据比对",
         body={"year": "2099", "aae011": "jiaq"}, label="空年全路径(清+重算)"),
]

FX_TC90_MIN = ("INSERT INTO tc90 (atc900, atb930, aab001, aab004, aac001, aac002, aac003, aac004, "
               "atb90r, atc90f, aae100, aae002, aae003, aae011, aaa100, aaa101, aaa301) VALUES "
               "({atc}, 20990099, {unit}, '探针户头097', {atc}, '{idc}', '{name}', '1', "
               "'1', '1', '1', '209901', '209901', 'jiaq', '209900000000', '吉林省探针区', 2800)")
TC90_90601 = dict(atc=20990601, unit=20999910, idc=id_full("22018319990101980"), name="探针基数员097")
TC90_90701 = dict(atc=20990701, unit=20999910, idc=id_full("22018319990101981"), name="探针审核员097")


# ────────────────────────── 夹具 ──────────────────────────
def fx_bc06_setup():
    """BC-06 核对夹具: 隔离户头9991(aa03/ab01) + tc90 + aa97 批次行。先清后插幂等。"""
    for s in ("DELETE FROM aa97 WHERE aaa970=2099910",
              "DELETE FROM tc90 WHERE atc900=20990601",
              "DELETE FROM ab01 WHERE aab001=20999910",
              "DELETE FROM aa03 WHERE aaa030=9991"):
        sql_exec(s)
    sql_exec("INSERT INTO aa03 (aaa030, aaa031) VALUES (9991, '探针基数户头097')")
    sql_exec("INSERT INTO ab01 (aab001, aaa030, aaa031) VALUES (20999910, 9991, '探针基数户头097')")
    sql_exec(FX_TC90_MIN.format(**TC90_90601))
    sql_exec("INSERT INTO aa97 (aaa970, aae001, aab001, aab004, aaa030, aaa100, aaa110, aaa120, "
             "aaa130, atc900, aac001, aac003, aac002, aaa301_1, aae011) VALUES "
             "(2099910, 2099, 20999910, '探针基数户头097', 9991, '209900000000', '209900000000', "
             "'209900000000', '209900000000', 20990601, 20990601, '探针基数员097', "
             f"'{TC90_90601['idc']}', 3333, 'jiaq')")
    return sql("SELECT COUNT(*) FROM aa97 WHERE aaa970=2099910") == "1"


def fx_bc06_teardown():
    for s in ("DELETE FROM aa97 WHERE aaa970=2099910",
              "DELETE FROM tc90 WHERE atc900=20990601",
              "DELETE FROM ab01 WHERE aab001=20999910",
              "DELETE FROM aa03 WHERE aaa030=9991"):
        sql_exec(s)


def fx_bc05_run():
    for s in ("DELETE FROM tb91 WHERE atb910=20990701",
              "DELETE FROM tc90 WHERE atc900=20990701"):
        sql_exec(s)
    sql_exec(FX_TC90_MIN.format(**TC90_90701))
    sql_exec("INSERT INTO tb91 (atb910, atb913, atb911, aae011, aae002, aae003, atb912, atb91z) VALUES "
             "(20990701, '探针审核员097', '20', 'jiaq', '209901', '209901', '1', 20990701)")


def fx_bc05_teardown():
    for s in ("DELETE FROM tb91 WHERE atb910=20990701",
              "DELETE FROM tc90 WHERE atc900=20990701"):
        sql_exec(s)


def tb90_dynamic_insert(atb900):
    base = (f"INSERT INTO tb90 (atb900, atb931, aab001, aae011, aae002) VALUES "
            f"({atb900}, '探针变更单元097', 20999910, 'jiaq', '209901')")
    sql_exec(f"DELETE FROM tb90 WHERE atb900={atb900}")
    sql_exec(base)
    if sql(f"SELECT COUNT(*) FROM tb90 WHERE atb900={atb900}") == "1":
        return True
    r = subprocess.run(["psql", PG, "-tAc",
                        "SELECT column_name||'|'||data_type||'|'||is_nullable||'|'||coalesce(column_default,'-') "
                        "FROM information_schema.columns WHERE table_name='tb90' ORDER BY ordinal_position"],
                       capture_output=True, text=True)
    names, vals = ["atb900"], [str(atb900)]
    for line in r.stdout.splitlines():
        nm, tp, nul, df = line.split("|")
        if nm == "atb900" or nul == "YES" or df != "-":
            continue
        names.append(nm)
        if "char" in tp or "text" in tp:
            vals.append("'探针097'")
        elif "time" in tp:
            vals.append("now()")
        elif "num" in tp or "int" in tp:
            vals.append("2099")
        else:
            vals.append("'x'")
    sql_exec(f"INSERT INTO tb90 ({','.join(names)}) VALUES ({','.join(vals)})")
    return sql(f"SELECT COUNT(*) FROM tb90 WHERE atb900={atb900}") == "1"


def fx_bc04_setup():
    if not tb90_dynamic_insert(20999871):
        return None
    row = json.loads(sql("SELECT row_to_json(t)::text FROM (SELECT * FROM tb90 WHERE atb900=20999871) t"))
    col = next((k for k, v in sorted(row.items())
                if isinstance(v, str) and v == "探针变更单元097"), "atb931")
    return {"rows": [{"__state": "modified", "atb900": 20999871, col: "探针变更单元097"}]}


def fx_bc04_teardown():
    sql_exec("DELETE FROM tb90 WHERE atb900=20999871")


def fx_bc50_setup():
    A030, B301, T930, T900 = 999001, 20990983, 20990981, 20990982
    C90A, C90B, C90C = 20990805, 20990807, 20990809
    NM_A, NM_B = "报盘探针员A卷50", "报盘探针员B卷50"
    YM = "209906"
    id_a, id_b = id_full("22018319990101995"), id_full("22018319990101999")
    ins_tc90 = ("INSERT INTO tc90 (atc900, aac001, aac003, aac002, aab001, aab004, atb930, atb900, atb90r, "
                "aae002, aae003, aae00p, atc90c, atc90i, bbb001, bbb002, atc90av, aac004, aac006, aae005) VALUES "
                "({atc900}, {aac001}, '{nm}', '{id}', {b301}, '报盘探针单元卷50', {t930}, {t900}, '{r5}', "
                "'209901', '209901', '1', '{c90c}', {c90i}, '01', '{bbb002}', {av}, '1', '1999-01-01', '13000000000')")
    sql_exec(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({A030}, '报盘探针户头卷50')")
    sql_exec(f"INSERT INTO ab01 (aab001, aaa030, aaa031) VALUES ({B301}, {A030}, '报盘探针户头卷50')")
    sql_exec(f"INSERT INTO tb93 (atb930, atb900, atb931, aab001) VALUES ({T930}, {T900}, '报盘探针单元卷50', {B301})")
    sql_exec(ins_tc90.format(atc900=C90A, aac001=C90A, nm=NM_A, id=id_a, b301=B301, t930=T930, t900=T900,
                             r5="3", c90c="2099-01-15", c90i="NULL", bbb002="103", av="NULL"))
    sql_exec(ins_tc90.format(atc900=C90B, aac001=C90B, nm=NM_B, id=id_b, b301=B301, t930=T930, t900=T900,
                             r5="5", c90c="2099-01-15", c90i="'2099-01-15'", bbb002="103", av="209908"))
    sql_exec(ins_tc90.format(atc900=C90C, aac001=C90C, nm=NM_A, id=id_a, b301=B301, t930=T930, t900=T900,
                             r5="5", c90c="2099-01-15", c90i="'2099-01-15'", bbb002="103", av="NULL"))
    sql_exec(f"INSERT INTO tc93 (atc930, atc900, aac003, aac002, aac001, aab001, atb930, atb900, aae002, "
             f"aae214, atc931, atc93k, atc93aa, atc93be, atc93bd, atc93w4, atc93w21, baa001, baa002, "
             f"baa003, caa002, atc93d, aae011) VALUES "
             f"(20990851, {C90A}, '{NM_A}', '{id_a}', {C90A}, {B301}, {T930}, {T900}, {YM}, "
             f"'1', {YM}, 10, 1000, 100, 50, 7, 3, 11, 12, 13, 14, 450, 'jiaq')")
    sql_exec(f"INSERT INTO tc93 (atc930, atc900, aac003, aac002, aac001, aab001, atb930, atb900, aae002, "
             f"aae214, atc931, atc93k, atc93aa, atc93be, atc93bd, atc93w4, atc93w21, baa001, baa002, "
             f"baa003, caa002, atc93d, aae011) VALUES "
             f"(20990853, {C90B}, '{NM_B}', '{id_b}', {C90B}, {B301}, {T930}, {T900}, {YM}, "
             f"'1', NULL, 0, 800, NULL, NULL, NULL, NULL, 21, 22, 23, 24, 600, 'jiaq')")
    sql_exec(f"INSERT INTO tc8m (atc8m0, atb930, atb931, aab001, atc8g7, aaa030, atc931, aae011) "
             f"VALUES (20990860, {T930}, '报盘探针单元卷50', {B301}, 209906, {A030}, 209906, 'jiaq')")


def fx_bc50_teardown():
    A030, B301, T930, T900 = 999001, 20990983, 20990981, 20990982
    NM_A, NM_B, YEAR = "报盘探针员A卷50", "报盘探针员B卷50", "2099"
    for s in (f"DELETE FROM tc30_bp01 WHERE aaa030={A030}",
              f"DELETE FROM tc30_bp02 WHERE aaa030={A030}",
              f"DELETE FROM tc30_bp03 WHERE aaa030={A030}",
              f"DELETE FROM tc93_ss WHERE year='{YEAR}' AND aac003 IN ('{NM_A}','{NM_B}')",
              f"DELETE FROM tc93_db WHERE aac003 IN ('{NM_A}','{NM_B}') OR id=209909399",
              f"DELETE FROM tc93 WHERE atb930={T930}",
              f"DELETE FROM tc90 WHERE atb930={T930}",
              f"DELETE FROM tc8m WHERE atb930={T930}",
              f"DELETE FROM tb93 WHERE atb930={T930}",
              f"DELETE FROM ab01 WHERE aab001={B301}",
              f"DELETE FROM aa03 WHERE aaa030={A030}"):
        sql_exec(s)


def fx_bc10_setup():
    sql_exec("DELETE FROM tc90 WHERE aac002='999999190001019999'")
    sql_exec("INSERT INTO tc90 (atc900, atb930, aab001, aac001, aac002, aac003, bbb001, aae100, atb90r, "
             "atc90f, aae002, aae003, aae011, aae013) VALUES "
             "(20990101, 20990099, 20990001, 20990101, '999999190001019999', '测试账号员', "
             "'TEST-ACCT-001', '1', '1', '1', '209901', '209912', 'jiaq', '探针夹具097')")
    return sql("SELECT COUNT(*) FROM tc90 WHERE aac002='999999190001019999'") == "1"


def fx_bc10_teardown():
    sql_exec("DELETE FROM tc90 WHERE aac002='999999190001019999'")


def fx_bc11_setup():
    sql_exec(f"DELETE FROM aa98 WHERE {MK98}")
    body = {"rows": [dict({"__state": "new", "aaa981": "1", "aaa982": 60000, "aaa983": 60,
                           "aaa984": 300, "aaa985": 3500, "aaa986": 20000, "aaa987": 209901,
                           "aaa988": 209912, "aae036": now_s(), **BAE})]}
    _, st, _ = new_post("/interaction/REQ-tdgg_cont-update", body)
    rid = sql(f"SELECT min(id) FROM aa98 WHERE {MK98}")
    return {"rows": [{"__state": "modified", "id": int(rid), "aaa985": 3500}]} if (st == 200 and rid) else None


def fx_bc11_teardown():
    sql_exec(f"DELETE FROM aa98 WHERE {MK98}")


# ────────────────────────── 预检 ──────────────────────────
def preflight_keys():
    keys = {}
    keys["year_aa97"] = sql("SELECT COALESCE(max(aae001),2024) FROM aa97 WHERE aae001 < 2099") or "2024"
    keys["mon_tc93"] = sql("SELECT COALESCE(max(atc931),202401) FROM tc93 "
                           "WHERE atc931 BETWEEN 190001 AND 208812") or "202401"
    keys["id_tc90"] = sql("SELECT aac002 FROM tc90 WHERE atb90r='3' AND aac002 IS NOT NULL "
                          "AND aac002 NOT LIKE '9999%' AND aac002 <> '22018319990101887' "
                          "AND aac003 NOT LIKE '重放%' AND aac003 NOT LIKE '测试%' AND aac003 NOT LIKE '探针%' "
                          "AND aac003 NOT LIKE '报盘%' ORDER BY atc900 ASC LIMIT 1") or ""
    keys["atb900"] = sql("SELECT COALESCE(min(atb900),0) FROM tb90 WHERE atb900 < 209900000000") or "0"
    return keys


def apply_keys(keys):
    for op in QUERY_OPS:
        if op["chain"] == "BC-04":
            op["cond"] = f"atb900={keys['atb900']}"
            op["params"] = {"atb900": keys["atb900"]}
        elif op["chain"] == "BC-06":
            op["cond"] = f"aae001={keys['year_aa97']}"
            op["params"] = {"aae001": keys["year_aa97"]}
        elif op["chain"] == "BC-08":
            op["cond"] = f"atc931={keys['mon_tc93']}"
            op["params"] = {"atc931": keys["mon_tc93"]}
        elif op["chain"] == "BC-10":
            op["cond"] = f"aac002='{keys['id_tc90']}'"
            op["params"] = {"aac002": keys["id_tc90"]}
        op["params"]["store"] = op.get("new_store", op["store"])  # 钉住 store(免默认路由歧义)


def new_query_url(op):
    q = urllib.parse.urlencode({k: v for k, v in op["params"].items() if v != ""})
    return "/interaction/" + urllib.parse.quote(op["inter"], safe="") + ("?" + q if q else "")


def check():
    keys = preflight_keys()
    apply_keys(keys)
    print("真实键:", json.dumps(keys, ensure_ascii=False))
    ok_new = ok_old = 0
    for op in QUERY_OPS:
        url = new_query_url(op)
        try:
            _, st, body = new_get(url)
            j = json.loads(body)
            err = j.get("error")
            print(f"[NEW] {op['chain']} {op['op']} -> HTTP {st} rows={len(j.get('rows') or [])} "
                  f"total={j.get('totalCount')} {'OK' if st == 200 and not err else 'ERR ' + str(err)[:60]}")
            ok_new += st == 200 and not err
        except Exception as e:
            print(f"[NEW] {op['chain']} {op['op']} -> EXC {e}")
        try:
            _, st, txt = old_query_call(op)
            nr, rc = old_rows(txt)
            print(f"[OLD] {op['chain']} {op['op']} -> HTTP {st} rows={nr} {st:.0f}ms" if False else
                  f"[OLD] {op['chain']} {op['op']} -> HTTP {st} rows={nr}")
            ok_old += st == 200 and nr is not None
        except Exception as e:
            print(f"[OLD] {op['chain']} {op['op']} -> EXC {e}")
    print(f"\n预检: 新侧 {ok_new}/{len(QUERY_OPS)}, 旧侧 {ok_old}/{len(QUERY_OPS)}")
    return ok_new == len(QUERY_OPS) and ok_old == len(QUERY_OPS)


# ────────────────────────── 采样 ──────────────────────────
def sample(call, n=RUNS, per_run=None):
    """预热 1 次 + 计时 n 次。返回 (runs, medians, markers, last_body)。"""
    holder = {}

    def wrap():
        ms, st, body = call()
        holder["last"] = (ms, st, body)
        return ms, st, body

    try:
        wrap()
    except Exception:
        pass
    runs, markers = [], []
    for _ in range(n):
        if per_run:
            try:
                per_run()
            except Exception:
                pass
        try:
            ms, st, body = wrap()
            runs.append(round(ms, 1))
            markers.append(str(st))
        except urllib.error.HTTPError as e:
            try:
                e.read()
            except Exception:
                pass
            runs.append(None)
            markers.append(f"HTTP{e.code}")
        except Exception as e:
            runs.append(None)
            markers.append("EXC:" + str(e)[:40])
    ok = [x for x in runs if x is not None]
    med = round(statistics.median(ok), 1) if len(ok) >= (n // 2 + 1) else None
    return runs, med, markers, holder.get("last")


def vol_snapshot():
    """数据量级: 关键表行数 — 旧侧=.60 上次同步 read_rows(/sync/status), 新侧=PG count(*)。"""
    tables = ["TC90", "TC90_YY", "TC93", "TC93_SS", "TC9E", "TC07", "AA97", "AA81", "TB90", "TB91"]
    sync = {}
    try:
        with urllib.request.urlopen(NEW + "/sync/status", timeout=20) as r:
            last = json.load(r).get("last") or []
        for row in last:
            t = (row.get("table_name") or "").upper()
            if t and t not in sync:
                sync[t] = row.get("read_rows")
    except Exception:
        pass
    out = []
    for t in tables:
        pg = sql(f"SELECT COUNT(*) FROM {t.lower()}") if sql(
            "SELECT to_regclass('%s')" % t.lower()) not in ("", "NULL", None) else "?"
        out.append((t, sync.get(t, "—"), pg))
    return out


def view_anomaly_probe():
    """BC-03 附加: V_TC90_AB01_TB93 视图 count(*) 两侧单发实测(PG statement_timeout=90s)。"""
    out = {}
    # 旧侧: 该视图 10 行查询单发(带条件 1=1)
    op = dict(page="/lemis/pages/td/c/ay/tdcay_cont.jsp", store="v_tc90_ab01_tb93Store_grid",
              inter="REQ-43d227156e3a41e4821d47480b2f14ae",
              entity=E + "V.V_TC90_AB01_TB93", cond="1=1")
    try:
        ms, st, txt = old_query_call(op)
        nr, _ = old_rows(txt)
        out["old_ms"] = round(ms, 1)
        out["old_rows"] = nr
    except Exception as e:
        out["old_ms"] = None
        out["old_err"] = str(e)[:40]
    # 新侧: PG 视图 count(*) 单发(90s 上限)
    t0 = time.perf_counter()
    r = subprocess.run(["psql", PG, "-c", "SET statement_timeout='90s'", "-c",
                        "SELECT count(*) FROM v_tc90_ab01_tb93"],
                       capture_output=True, text=True, timeout=120)
    dt = (time.perf_counter() - t0) * 1000.0
    out["new_ms"] = round(dt, 1) if r.returncode == 0 else None
    out["new_note"] = ("count(*) 完成" if r.returncode == 0 else
                       ("count(*) 超时(>90s, statement_timeout 击杀)" if "timeout" in (r.stderr or "").lower()
                        else "count(*) 报错: " + (r.stderr or "")[:60].strip()))
    return out


# ────────────────────────── 主流程 ──────────────────────────
def main_run():
    keys = preflight_keys()
    apply_keys(keys)
    print("真实键:", json.dumps(keys, ensure_ascii=False))
    started = now_s()
    lines = []          # p97_timings.txt 行
    result = {}         # md 生成数据

    def emit(chain, op, side, runs, med, extra=""):
        rs = ",".join("N/A" if x is None else str(x) for x in runs)
        lines.append(f"{chain} | {op} | {side} | [{rs}] | median={med if med is not None else 'N/A'}ms"
                     + (f" | {extra}" if extra else ""))

    # ── 查询类 ──
    for op in QUERY_OPS:
        print(f"\n== 查询 {op['chain']} {op['op']} (cond={op['cond']})")
        runs, med, marks, last = sample(lambda: old_query_call(op))
        nr = None
        if last:
            nr, _ = old_rows(last[2])
        emit(op["chain"], op["op"], "OLD", runs, med, f"rows={nr} http={marks}")
        print(f"  OLD runs={runs} med={med} rows={nr}")
        o = dict(runs=runs, med=med, rows=nr)
        if op.get("new_oneshot"):
            # 新侧该形状已知 >30s(视图 count(*) 无法完成): 单发有界实测, 不烧 7 次
            try:
                ms, st, body = new_get(new_query_url(op), timeout=60)
                runs_n, med_n, marks_n = [round(ms, 1)], round(ms, 1), [str(st)]
                last_n = (ms, st, body)
            except Exception as ex:
                runs_n, med_n, marks_n, last_n = [None], None, ["超时" if "timed out" in str(ex) else "EXC"], None
            n = dict(runs=runs_n, med=med_n, rows=None, total=None, oneshot=True, markers=marks_n)
            emit(op["chain"], op["op"], "NEW", runs_n, med_n,
                 f"单发有界实测({marks_n[0]}): 60s 客户端上限" + ("" if med_n else " — 视图 count(*) 未能在界内完成"))
            print(f"  NEW oneshot runs={runs_n} med={med_n}")
            result.setdefault(op["chain"], {})["q"] = dict(
                op=op["op"], cond=op["cond"], old=o, new=n)
            continue
        runs, med, marks, last = sample(lambda: new_get(new_query_url(op)))
        nr = tot = None
        if last:
            nr, tot = new_rows(last[2])
        emit(op["chain"], op["op"], "NEW", runs, med, f"rows={nr} total={tot} http={marks}")
        print(f"  NEW runs={runs} med={med} rows={nr} total={tot}")
        result.setdefault(op["chain"], {})["q"] = dict(
            op=op["op"], cond=op["cond"], old=o,
            new=dict(runs=runs, med=med, rows=nr, total=tot))

    # ── 写入类 ──
    for wop in WRITE_OPS:
        chain = wop["chain"]
        qold = result.get(chain, {}).get("q", {}).get("old", {})
        entry = dict(op=wop["op"], label=wop["label"], path=wop.get("path"), old_q_med=qold.get("med"))
        kind = wop.get("kind")
        body, per_run, teardown = wop.get("body"), None, None
        print(f"\n== 写入 {chain} {wop['op']} [{wop['label']}]")
        if kind == "tb90_save":
            body = fx_bc04_setup()
            teardown = fx_bc04_teardown
            if body is None:
                entry["new"] = None
                result.setdefault(chain, {})["w"] = entry
                emit(chain, wop["op"], "NEW", [None] * RUNS, None, "夹具失败")
                continue
        elif kind == "xinq_commit":
            per_run, teardown = fx_bc05_run, fx_bc05_teardown
            body = lambda: {"tc90": {"atc900": 20990701, "atb90r": "3", **BAE},   # noqa: E731
                            "tb91": {"atb910": 20990701, "atb912": "3", "bae036": now_s(), **BAE}}
        elif kind == "aa98_save":
            body = fx_bc11_setup()
            teardown = fx_bc11_teardown
            if body is None:
                entry["new"] = None
                result.setdefault(chain, {})["w"] = entry
                emit(chain, wop["op"], "NEW", [None] * RUNS, None, "夹具失败")
                continue
        elif chain == "BC-06":
            if not fx_bc06_setup():
                entry["new"] = None
                result.setdefault(chain, {})["w"] = entry
                emit(chain, wop["op"], "NEW", [None] * RUNS, None, "夹具失败")
                continue
            teardown = fx_bc06_teardown
        elif chain == "BC-07":
            fx_bc50_setup()
            teardown = fx_bc50_teardown
        elif chain == "BC-10":
            if not fx_bc10_setup():
                entry["new"] = None
                result.setdefault(chain, {})["w"] = entry
                emit(chain, wop["op"], "NEW", [None] * RUNS, None, "夹具失败")
                continue
            teardown = fx_bc10_teardown

        def call(w=wop, b=body):
            bb = b() if callable(b) else b
            return new_post(w.get("path"), bb)

        runs, med, marks, last = sample(call, per_run=per_run)
        ac = em = None
        if last and last[1] == 200:
            ac, em = app_code(last[2])
        emit(chain, wop["op"], "NEW", runs, med,
             f"http={marks} appCode={ac}" + (f" {em}" if em and ac not in (1, 200, None) else ""))
        print(f"  NEW runs={runs} med={med} marks={marks} appCode={ac} {em}")
        entry.update(new=dict(runs=runs, med=med, markers=marks), last_appCode=ac, last_errMsg=em)
        result.setdefault(chain, {})["w"] = entry
        if teardown:
            teardown()

    # ── BC-03 附加: V_TC90_AB01_TB93 视图异常单发实测 ──
    print("\n== 附加 V_TC90_AB01_TB93 视图 count(*) 单发实测")
    va = view_anomaly_probe()
    print(f"  旧侧视图10行查询={va.get('old_ms')}ms rows={va.get('old_rows')}; 新侧 {va.get('new_note')} ({va.get('new_ms')}ms)")
    lines.append(f"BC-03 | 附加:V_TC90_AB01_TB93视图count(*)单发 | OLD | [单发] | {va.get('old_ms')}ms | rows={va.get('old_rows')}")
    lines.append(f"BC-03 | 附加:V_TC90_AB01_TB93视图count(*)单发 | NEW | [单发] | {va.get('new_ms') if va.get('new_ms') is not None else '>90000(超时)'}ms | {va.get('new_note')}")
    result.setdefault("BC-03", {})["view_anomaly"] = va

    # ── 输出 1: 逐次原始计时 ──
    with open(os.path.join(REPO, "work", "p97_timings.txt"), "w", encoding="utf-8") as f:
        f.write(f"# p97 逐次原始计时 — 12 链关键操作新旧同数据响应时间对照 (桥单 20261201-097)\n")
        f.write(f"# 采数时刻: {started} ~ {now_s()}; 每操作=预热1次(不计)+7次计时; 单位=ms; N/A=该次失败(超时/HTTP错误)\n")
        f.write(f"# 行格式: 链ID | 操作名 | 侧 | 逐次毫秒列表 | 中位数 | 备注\n\n")
        f.write("\n".join(lines) + "\n")

    with open(os.path.join(REPO, "work", "p97_result.json"), "w", encoding="utf-8") as f:
        json.dump({"started": started, "keys": keys, "chains": result}, f,
                  ensure_ascii=False, indent=1, default=str)
    print("\n采样完成 -> work/p97_timings.txt + work/p97_result.json")
    return result, keys, started


# ────────────────────────── 报告生成 ──────────────────────────
# 形状级解释(红面用; 看不出的写"需单开甄别")
EXPLAIN = {
    "BC-01": "两侧同为 TC90 全表前10行; 新侧每次多跑一条 count(*) 全表计数(QueryExecutor 固定形状), 旧侧 synCount=false 不计数",
    "BC-02": "TC9E 两侧均空表; 计时=空扫描+全表计数, 差值主要来自新侧 count(*) 与框架开销",
    "BC-03": "两侧同查 V_TC90_AB01_TB93 视图; 旧侧走 Oracle 视图索引路径, 新侧 PG 每次多跑 view 上 count(*) 全量计数",
    "BC-04": "两侧同为 TB90 主键等值取行; 差值=新侧 count(*) 全量计数+框架开销",
    "BC-05": "两侧同查 V_TC90_TB91(按 atb911 分段 UNION 视图); 新侧对该 UNION 视图再跑一条 count(*) 全量计数",
    "BC-06": "AA97 按年度等值; 新侧多跑同条件 count(*)",
    "BC-07": "TC90_YY 小表; 差值=框架开销级",
    "BC-08": "TC93 大表(121万行)按月等值; 新侧同条件 count(*) 需扫月度全集, 旧侧不计数",
    "BC-09": "两侧同查 V_AB01_TB90_TB93 视图; 差值=新侧 count(*)+框架开销",
    "BC-10": "主键等值单行; 差值=新侧 count(*) 主键计数+框架开销",
    "BC-11": "AA81 小表; 差值=框架开销级",
    "BC-41": "TC07 大表(38万行)全表前10行; 新侧多跑 count(*) 全表计数, 旧侧不计数",
    "BC-12": "TC93_SS 中表(4万行); 新侧多跑 count(*) 全表计数",
}
# 新侧更慢时的形状级解释
EXPLAIN_NEW = {
    "BC-05": "PG 侧 V_TC90_TB91=按 atb911 分段 UNION 视图(旧系统同款脸), 新侧查询在该视图上做 count(*) 全量计数+取样, 视图整体展开开销大 — 需单开甄别(视图物化/计数缓存, 二阶段)",
    "BC-08": "PG 侧 tc93(121万行) 上 atc931 无索引, count(*)+取样走全表顺序扫; 旧侧 Oracle 按月索引走窄扫 — 建议二阶段补 atc931 索引",
    "BC-09": "V_AB01_TB90_TB93 视图(925 行)上 count(*)+两表 join 展开开销; 绝对值 0.5s 级, 挂观察不阻塞",
}


def gen_md(result, keys, started, vol):
    old_ms = lambda e: (e or {}).get("med")  # noqa: E731
    rows_md = []
    reds = []
    na = []
    for op in QUERY_OPS:
        c = result.get(op["chain"], {}).get("q")
        if not c:
            continue
        o, n = old_ms(c.get("old")), old_ms(c.get("new"))
        if o is None or n is None:
            if (c.get("new") or {}).get("oneshot"):
                ratio = "新侧超时"
                na.append(op["chain"])
            else:
                ratio = "N/A"
                na.append(op["chain"])
        else:
            r = max(o, n) / min(o, n)
            tag = "旧慢" if o >= n else "新慢"
            ratio = f"{r:.1f}x({tag})"
            if r > 2:
                reds.append((op["chain"], op["op"], o, n, r, tag))
        rows_md.append((op["chain"], c["op"], "查询", o, n, ratio, c.get("cond", "")))
    for wop in WRITE_OPS:
        c = result.get(wop["chain"], {}).get("w")
        if not c:
            continue
        n = old_ms((c or {}).get("new")) if c else None
        note = c.get("label", "")
        if c.get("last_appCode") is not None:
            note += f"; 末次appCode={c.get('last_appCode')}"
        if c.get("last_errMsg"):
            note += f" {c.get('last_errMsg')}"
        rows_md.append((wop["chain"], c["op"], "写入", c.get("old_q_med"), n, "口径差", note))
        if n is None:
            na.append(wop["chain"])

    L = []
    L.append("# 性能基线 — 12 链关键操作新旧同数据响应时间对照")
    L.append("")
    L.append("> 桥单 20261201-097。采数脚本 `scripts/p97_timing_probe.py`; 逐次原始计时 `work/p97_timings.txt`。")
    L.append("> 67 号总账链条状态表实列 13 行(BC-01~BC-12 + BC-41 保险补退补立行), 本对照全覆盖 13 行。")
    L.append("")
    L.append(f"采数时刻: {started} ~ {now_s()}")
    L.append("")
    L.append("## 一、采数环境")
    L.append("")
    L.append("| 项 | 值 |")
    L.append("|---|---|")
    L.append("| 新侧 | http://localhost:8080 — Kotlin/Spring Boot 工作台, PG 16 rainbow_rcpq, 免登录 |")
    L.append("| 旧侧 | http://localhost:8090/rcpq — 东软 Tomcat 8.5 本地场(CATALINA_HOME=/opt/apache-tomcat-8.5.100), 连 172.16.0.60 生产镜像 Oracle, jiaq 会话 |")
    L.append("| 数据口径 | 旧侧=.60 生产镜像; 新侧 PG=每日同步同构(2026-12-01 03:42 /sync/status 全表 OK)+UAT 隔离带(2099 段, 探针夹具全落 2099/999 段) |")
    L.append("| 同数据保证 | 查询类两侧同交互码+同过滤条件+同分页(旧 pageSize=10/synCount=false; 新侧 QueryExecutor 固定 10 行/页且自带 count(*) 全量计数); 真实键取自 PG 同步行(排 2099/夹具段) |")
    L.append("| 链定义 | rainbowpq/docs/写入重放战役/67-BC链条对比总账.md §二; 新侧操作形状=本仓 scripts/e2e_bc*.py 实测调用 |")
    L.append("| 方法 | 每操作预热 1 次(不计)+7 次计时取中位; 超时 30s; 失败记 N/A 不阻塞 |")
    L.append("| 写入类口径 | **旧侧禁写(铁律)**: 写入类旧侧一律不调, 旧侧侧值=同链页面装载查询腿(只读, 复用该链查询类中位); 新侧=写入腿真计时; 比值列标\"口径差\"不参与标红 |")
    L.append("")
    L.append("### 关键表数据量级 (PG count(*); 旧库=.60 生产镜像每日全量同步同构, 行数同源, 旧库明细行数不经本端点暴露)")
    L.append("")
    L.append("| 表 | PG 行数 |")
    L.append("|---|---|")
    for t, so, sn in vol:
        L.append(f"| {t} | {sn} |")
    L.append("")
    L.append("## 二、基线表 (中位数, ms)")
    L.append("")
    L.append("| 链 | 操作 | 类 | 旧中位 | 新中位 | 比值(max/min,方向) | 条件/口径 |")
    L.append("|---|---|---|---|---|---|---|")
    for chain, op, kind, o, n, ratio, note in rows_md:
        cell_o = f"{o:.0f}" if isinstance(o, (int, float)) else "N/A"
        cell_n = f"{n:.0f}" if isinstance(n, (int, float)) else "N/A"
        if chain == "BC-03" and kind == "查询" and cell_n == "N/A":
            cell_n = "超时(>60s 单发)"
        r_big = 0
        if isinstance(o, (int, float)) and isinstance(n, (int, float)) and min(o, n) > 0:
            r_big = max(o, n) / min(o, n)
        flag = " 🔴" if (kind == "查询" and r_big > 2) else ""
        L.append(f"| {chain} | {op} | {kind} | {cell_o} | {cell_n} | {ratio}{flag} | {note} |")
    L.append("")
    L.append("## 三、性能优化台账 (查询类比值>2× 标红, 双方向; 挂账不阻塞 UAT)")
    L.append("")
    if reds or (result.get("BC-03", {}).get("view_anomaly")):
        L.append("| 链 | 操作 | 方向 | 慢侧 ms | 快侧 ms | 倍数 | 形状级解释/建议 |")
        L.append("|---|---|---|---|---|---|---|")
        va = result.get("BC-03", {}).get("view_anomaly")
        if va:
            old_v = va.get("old_ms")
            new_v = va.get("new_ms")
            ratio_v = (f"≥{90000.0 / old_v:.0f}x(新慢)" if (old_v and not new_v) else
                       (f"{max(old_v, new_v) / min(old_v, new_v):.0f}x(新慢)" if (old_v and new_v) else "—"))
            L.append(f"| BC-03 | 附加:V_TC90_AB01_TB93 视图 count(*) 直查(新侧默认路由避开了该视图) "
                     f"| 新慢 | {'>90000(90s statement_timeout 击杀)' if not new_v else f'{new_v:.0f}'} | {old_v:.0f} | {ratio_v} | "
                     f"PG 侧该视图 count(*) 90s 无法完成; 市医保回盘页新侧默认路由走 TC9W1 避开, 但任何按此视图计数/装载的入口都会踩中 — 需单开甄别(视图重建或物化) |")
        for chain, op, o, n, r, tag in sorted(reds, key=lambda x: -x[4]):
            slow, fast = (o, n) if tag == "旧慢" else (n, o)
            exp = (EXPLAIN.get(chain) if tag == "旧慢" else EXPLAIN_NEW.get(chain)) or "需单开甄别"
            L.append(f"| {chain} | {op} | {tag} | {slow:.0f} | {fast:.0f} | {r:.1f}x | {exp} |")
    else:
        L.append("本轮查询类无比值>2× 红面。")
    L.append("")
    L.append("## 四、未对齐/降级口径名单")
    L.append("")
    if na:
        L.append(f"- 未完成腿: {', '.join(sorted(set(na)))} — BC-03 查询腿=新侧该视图 60s 单发未完成(见台账附加行); 其余=该腿失败或夹具未成, 详见基线表对应行与 timings 文件")
    else:
        L.append("- 无 — 13 行链全部两侧成对采到。")
    L.append("- 写入类 13 操作: 旧侧列均为同链查询腿只读复用(非写入腿), 比值不直接可比, 已标\"口径差\"。")
    L.append("- 写入类中 BC-01/03/08 为无批次守卫路径(补齐参数后批次查无即完成), BC-02/41 为查无守卫路径, BC-09 为空单元骨架路径, BC-12 为空年全路径 — 均不代表全量数据写入耗时, 已在备注注明。")
    L.append("")
    L.append("## 五、可复测说明")
    L.append("")
    L.append("```bash")
    L.append("# 前置: 新侧 8080 在跑; 旧侧 Tomcat 起: export CATALINA_HOME=/opt/apache-tomcat-8.5.100 && $CATALINA_HOME/bin/startup.sh")
    L.append("# 预检(不采数): python3 scripts/p97_timing_probe.py --check")
    L.append("# 全量采数(约 5-10 分钟, 产出两文件): python3 scripts/p97_timing_probe.py")
    L.append("```")
    L.append("")
    L.append("- 逐次原始计时: `work/p97_timings.txt`(每行=链ID/操作名/侧/逐次毫秒列表/中位数)")
    L.append("- 报告再生: 采数后 `docs/audit/性能基线.md` 由脚本同轮产出, 重跑即刷新")
    L.append("- 时段建议: 与本轮同时段(日同步后、业务空闲)复测可比性最好; 写入类夹具全落 2099/999 隔离段, 重跑安全")
    L.append("")
    path = os.path.join(REPO, "docs", "audit", "性能基线.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    return path


if __name__ == "__main__":
    if "--check" in sys.argv:
        ok = check()
        sys.exit(0 if ok else 1)
    result, keys, started = main_run()
    vol = vol_snapshot()
    path = gen_md(result, keys, started, vol)
    print("报告 ->", path)
