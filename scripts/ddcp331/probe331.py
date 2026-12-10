# -*- coding: utf-8 -*-
"""单331 池④波11·I002 P3 tdnb 月结算情况消费面整面 双层实弹第一层(写面探针)。

定谳前提(勘A 实录 work/ddcp331/331_kanA_tdnb_src.log + 331_kanA_tdnb_dialogs.log 亲读):
  统计写键 doTj :24-43: validate 门「请校验必录项!」(:26 半角叹号 byte 21 实锚)→
  getProcedure "PKG_统计报表.PRC_结算汇总表" [aae002+''](:30-33)→appCode==-1 alert errMsg
  (:34-38)→成功 doQuery(:40)=REQ-353af68215864109a067b80c718d8225 tj0z3Store form_2 单行回填
  (:45-51)。钻取六函数 :52-156: view1 tb93「结算单元列表」无 dialogData(全量)/view2 tb96
  flag:"0"/view3 tj0f1/view4 tb97/view6 tb9a/view8 tb96 flag:"1"「费用清单列表」; 钻取总闸
  if(!id_view1) :53/:69/:88/:105/:122/:139 全挂=立档 ⑥② 缺陷面不搬(有意差异)。
  后端 jshzb(TdStatCases.kt :1214-1277·单331 不改): prm 缺→''+'01' parseYmd8 fail→-1
  费用年月格式不正确; 写面=DELETE+INSERT tj0z4@prm(aae002,atj001,atb930,atb931,aab004 5 列
  ·tb90⋈tb93 EXCEPT tb96@prm)+DELETE+INSERT tj0z3@prm(10 列); 消零序列(无 seq 调用)。

净区月策略: jshzb 按月 DELETE+重建→打 209912(真实月域零扰动: 真实 tj0z3 数据至 202611·
  tb96@209912/tb97 2099 窗/tj0z3@209912/tj0z4@209912 S0 实拍全零)。tj0z3/tj0z4 不在同步面
  (GET /sync/tables 实拍 2026-12-10 []→无 TB99 式回写覆盖风险)。

夹具链(9e7 显式键域·零序列消耗): ab01×1(aab001=900000909·V_AB01_TB90_TB93/V_TB9A 内
  连接成员·run1 缺行=tb93 钻取掉行课)+tb90×2(atb900=900000904/905·aab004 单位名·aab001=
  900000909)+tb93×2(atb930=900000901 甲/900000902 乙·atb900 对上·atb931 单元名)+tb96×1
  (atb960=900000960·atb930=900000901·aab001=900000909·aae002=209912·atb961=100·atb962=20
  ·atb96z='1')+tb97×1(atb970=900000971·atb971=555.55·dstatus='1'·aae136='2099-12-15
  10:00:00')+tb9a×1(atb9a0=900000981·atb970=900000971·ukey=900000960·atb9a1=30·atb9a2='1'
  =V_TB9A WHERE 恒条件 pg_get_viewdef 实锚)。
预期(W1 后·C=S1 后 tb93 全表实测): atj001=C/atj001_1=1/atj001_2=C-1/atj002=1/atj002_1=
  555.55/atj003=1/atj003_1=30/atj004=1/atj004_1=100; tj0z4@209912=R_pre+1(夹具 900000902
  行 atb931/aab004 精确; R_pre=S0 态 missings 实拍)。

判据:
  - W1: POST /proc/PKG_统计报表.PRC_结算汇总表 {prm_aae002:"209912"}→appCode=1 errMsg=null;
  - Q0: GET REQ-353af682 tj0z3Store aae002=209912→1 行 10 列逐值;
  - Q1-Q5 五钻取: tb93 全量含夹具/tb96 flag0=1/flag1=1/tb97 窗=1(atb971=555.55)/tb9a=1
    (atb9a1=30·atb968/969 键缺席=v_tb9a 视图无列恒空=旧同形实证);
  - Q6 tj0f1: 旧弹窗同参(atj001=未结算单位+aae002)→rows 全 atj001 未结算单位+psql 总数
    R_pre+1+夹具行 psql 精确; +API atb930=900000902 追加过滤→恰 1 行(通道内容实证);
  - W2: POST {} 缺 prm→appCode=-1 费用年月格式不正确 零写面;
  - W3: POST prm="20991X" 恶形→同 -1 同文案 零写面;
  - AU audit: action='proc:PKG_统计报表.PRC_结算汇总表' delta=+3(网关 handler 前 audit·
    三 POST 均留痕·W2/W3 失败也留痕=321 课同族);
  - S9 终清(月界+9e7 键域双定界·子先父后)+SWEEP 七域全零+真实月域零扰动(tj0z3/tj0z4
    non2099 T0==T1)+seq 账平(canonical 12 序列: audit+3·余十一全零=消序列过程)。
S0 批始重入自清(带内定界)+PK 唯一性预检(ORA-01422 风险门前置·tb90.atb900/tb93.atb930
  等五键重复则 jshzb 对真实数据必炸=产品面证据非探针错)。
"""
import json
import subprocess
import urllib.parse
import urllib.request

BASE = "http://localhost:8080"
YM = "209912"                      # 净区月(真实月域零扰动·jshzb 按月 DELETE+重建之隔离月)
QCODE = "REQ-353af68215864109a067b80c718d8225"      # 旧 doQuery :47 tj0z3Store
R_TB93 = "REQ-bfc06df22aa84cbca2a4bb93f93ad76c"     # 旧 tb93 dialog :5
R_TB96 = "REQ-a6a3755a104f42fcba21d2cdd76d78fc"     # 旧 tb96 dialog :12
R_TJ0F1 = "REQ-cca32cfa153b4396b1506e307a9c1035"    # 旧 tj0f1 dialog :7
R_TB97 = "REQ-9b8ae8ec27cd4a1b8dc62ea1c786e28a"     # 旧 tb97 dialog :7
R_TB9A = "REQ-fd5c7a1714274137b2e3e1dccb5078de"     # 旧 tb9a dialog :7
PROC = "PKG_统计报表.PRC_结算汇总表"
U1, U2 = 900000901, 900000902       # tb93 夹具单元键(甲/乙)
L1, L2 = 900000904, 900000905       # tb90 夹具单位键
AAB = 900000909                     # 共用 aab001(tb90.aab001 NOT NULL)
T96, T97, T9A = 900000960, 900000971, 900000981   # tb96/tb97/tb9a 夹具键
NM1, NM2 = "探测结算单元甲331", "探测结算单元乙331"   # atb931
DW1, DW2 = "探测单位甲331", "探测单位乙331"          # tb90.aab004(钻取 tb9a 弹窗 dzzt 同源)
FIX_TS = "2099-12-15 10:00:00"      # tb97.aae136 定串(209912 窗内)

_results = []
def check(tag, ok, detail=""):
    print(("PASS" if ok else "FAIL") + f" [{tag}] {detail}")
    _results.append((tag, ok))

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        return "PGERR: " + r.stderr.strip()[:200]
    return r.stdout.strip()

def sec(tag, val):
    print(f"[{tag}] {json.dumps(val, ensure_ascii=False)[:600]}")

def api_get(path, params=None):
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    try:
        with urllib.request.urlopen(url, timeout=120) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:400]

def post(path, body):
    req = urllib.request.Request(BASE + path, method="POST",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:400]

def num(v):
    try:
        return float(str(v))
    except (TypeError, ValueError):
        return None

# ══ S0 批始: 七域重入自清(带内定界: 9e7 键域 + 209912 月界·子先父后) + 净空 + 守卫 ══
for sql in [
    f"DELETE FROM tb9a WHERE atb9a0={T9A}",
    f"DELETE FROM tb97 WHERE atb970={T97}",
    f"DELETE FROM tb96 WHERE atb960={T96}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U1},{U2})",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
    f"DELETE FROM tj0z3 WHERE aae002={YM}",
    f"DELETE FROM tj0z4 WHERE aae002={YM}",
]:
    r = psql(sql)
    if r.startswith("PGERR"):
        print("S0-cleanup-PGERR:", r)
band = psql(f"SELECT (SELECT count(*) FROM tb93 WHERE atb930 IN ({U1},{U2}))"
            f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2}))"
            f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
            f" || '|' || (SELECT count(*) FROM tb96 WHERE atb960={T96})"
            f" || '|' || (SELECT count(*) FROM tb97 WHERE atb970={T97})"
            f" || '|' || (SELECT count(*) FROM tb9a WHERE atb9a0={T9A})"
            f" || '|' || (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
            f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
check("S0-band-clear", band == "0|0|0|0|0|0|0|0", f"带内八域残={band}(净空·撞带 fail-fast)")
net = psql(f"SELECT (SELECT count(*) FROM tb96 WHERE aae002={YM})"
           f" || '|' || (SELECT count(*) FROM tb97 WHERE dstatus='1' AND aae136>='2099-12-01'"
           f" AND aae136<'2100-01-01')"
           f" || '|' || (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
           f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
check("S0-netzone-empty", net == "0|0|0|0", f"净区月四域={net}(真实 tb96@209912=0→atj001_1=1 确定性前提)")
dups = psql("SELECT (SELECT count(*) FROM (SELECT atb900 FROM tb90 GROUP BY atb900 HAVING count(*)>1) x)"
            " || '|' || (SELECT count(*) FROM (SELECT atb930 FROM tb93 GROUP BY atb930 HAVING count(*)>1) y)"
            " || '|' || (SELECT count(*) FROM (SELECT atb960 FROM tb96 GROUP BY atb960 HAVING count(*)>1) z)"
            " || '|' || (SELECT count(*) FROM (SELECT atb970 FROM tb97 GROUP BY atb970 HAVING count(*)>1) w)"
            " || '|' || (SELECT count(*) FROM (SELECT atb9a0 FROM tb9a GROUP BY atb9a0 HAVING count(*)>1) v)")
check("S0-pk-unique-guard", dups == "0|0|0|0|0", f"五键重复={dups}(0=jshzb ORA-01422 风险门前置全绿)")

SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
def seqv(n):
    return psql(f"SELECT last_value FROM {n}")
PRE = {n: seqv(n) for n in SEQS}
T0 = {t: psql(f"SELECT count(*) FROM {t}") for t in
      ["tb93", "tb90", "ab01", "tb96", "tb97", "tb9a", "tj0z3", "tj0z4"]}
NZ0 = {"tj0z3_non2099": psql(f"SELECT count(*) FROM tj0z3 WHERE aae002<>{YM}"),
       "tj0z4_non2099": psql(f"SELECT count(*) FROM tj0z4 WHERE aae002<>{YM}")}
AU0 = psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'")
# R_pre=S0 态 missings 实拍(旧 tb90⋈tb93 EXCEPT tb96@净区月·jshzb :1241 同式)
R_PRE = int(psql("SELECT count(*) FROM (SELECT b.atb930 FROM tb90 a, tb93 b WHERE a.atb900=b.atb900"
                 f" EXCEPT SELECT atb930 FROM tb96 WHERE aae002={YM}) t"))
sec("S0_seq_snap", PRE)
sec("S0_guard", {"tables_T0": T0, "non2099": NZ0, "audit_pre": AU0, "R_pre": R_PRE})

# ══ S1 夹具: ab01→tb90×2→tb93×2→tb96→tb97→tb9a(9e7 显式键域·零序列消耗) ══
# ab01=V_AB01_TB90_TB93/V_TB9A 内连接成员(run1 课: 缺 ab01 行→tb93 钻取视图掉行/tb9a
# 视图 a.aab001=d.aab001 断链)+tb9a.atb9a2='1'=V_TB9A WHERE 恒定条件(pg_get_viewdef 实锚)
fix_sqls = [
    f"INSERT INTO ab01 (aab001, aab004) VALUES ({AAB}, '{DW1}')",
    f"INSERT INTO tb90 (atb900, aab001, aab004) VALUES ({L1}, {AAB}, '{DW1}')",
    f"INSERT INTO tb90 (atb900, aab001, aab004) VALUES ({L2}, {AAB}, '{DW2}')",
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U1}, '{NM1}', {L1}, {AAB})",
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U2}, '{NM2}', {L2}, {AAB})",
    f"INSERT INTO tb96 (atb960, atb930, atb931, aab001, aab004, aae002, atb961, atb962, atb96z)"
    f" VALUES ({T96}, {U1}, '{NM1}', {AAB}, '{DW1}', {YM}, 100, 20, '1')",
    f"INSERT INTO tb97 (atb970, atb971, dstatus, aae136, atb976)"
    f" VALUES ({T97}, 555.55, '1', '{FIX_TS}', '1')",
    f"INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2)"
    f" VALUES ({T9A}, {T97}, {T96}, 30, '1')",
]
ok_ins = True
for sql in fix_sqls:
    r = psql(sql)
    if r.startswith("PGERR"):
        ok_ins = False
        print("S1-PGERR:", r)
got = psql(f"SELECT (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
           f" || '|' || (SELECT count(*) FROM tb93 WHERE atb930 IN ({U1},{U2}))"
           f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2}))"
           f" || '|' || (SELECT count(*) FROM tb96 WHERE atb960={T96})"
           f" || '|' || (SELECT count(*) FROM tb97 WHERE atb970={T97})"
           f" || '|' || (SELECT count(*) FROM tb9a WHERE atb9a0={T9A})")
check("S1-fixtures-inserted", ok_ins and got == "1|2|2|1|1|1",
      f"六表带内行={got}(预期 1|2|2|1|1|1)")
C = int(psql("SELECT count(*) FROM tb93"))   # W1 后 atj001 预期值(S1 后全表实测·含夹具 2)

# ══ W1 统计写腿: POST /proc {prm_aae002:209912}→appCode=1+零序列过程 ══
st, dw = post(f"/proc/{urllib.parse.quote(PROC)}", {"prm_aae002": YM})
check("W1-proc-response", st == 200 and dw.get("appCode") == 1 and dw.get("errMsg") is None,
      f"st={st} resp={json.dumps(dw, ensure_ascii=False)[:160]}"
      f"(旧 :30-33 getProcedure→appCode!=-1 支=成功·errMsg=null 同态·run1 形制课="
      f"errMsg 键在值为 null≠键缺席)")
tj0z3_db = psql(f"SELECT aae002, atj001, atj001_1, atj001_2, atj002, atj002_1, atj003,"
                f" atj003_1, atj004, atj004_1 FROM tj0z3 WHERE aae002={YM}")
exp_row = f"{YM}|{C}|1|{C-1}|1|556|1|30|1|100"
check("W1-tj0z3-db", tj0z3_db == exp_row,
      f"tj0z3={tj0z3_db}(预期 {exp_row}·10 列逐值: atj001=C 实测/atj001_1=1 夹具/tj0z4 "
      f"C-1/atj002_1=556=tj0z3 全 atj 列 numeric(12,0) 整型精度四舍五入〔PG DDL 照抄 "
      f"Oracle NUMBER scale·information_schema 实拍 run2 课〕/tb9a 30/tb96z=1 欠费 100)")
z4 = psql(f"SELECT count(*) FROM tj0z4 WHERE aae002={YM}")
z4_fix = psql(f"SELECT atj001, atb930, atb931, aab004 FROM tj0z4 WHERE aae002={YM}"
              f" AND atb930={U2}")
check("W1-tj0z4-db", z4 == str(R_PRE + 1) and z4_fix == f"未结算单位|{U2}|{NM2}|{DW2}",
      f"tj0z4@{YM}={z4}(S0 态 R_pre={R_PRE}+1 夹具乙)·夹具行={z4_fix}"
      f"(atj001 常量/atb931=tb93 ⋈/aab004=tb90 ⋈ 逐值)")

# ══ Q0 统计回填腿: 旧 doQuery :45-51 REQ-353af682 tj0z3Store 单行 ══
st, d = api_get(f"/interaction/{QCODE}", {"store": "tj0z3Store", "aae002": YM,
                                          "page": "1", "pageSize": "10"})
r0 = (d.get("rows") or [{}])[0]
q0ok = (st == 200 and len(d.get("rows") or []) == 1
        and num(r0.get("atj001")) == C and num(r0.get("atj001_1")) == 1
        and num(r0.get("atj001_2")) == C - 1 and num(r0.get("atj002")) == 1
        and num(r0.get("atj002_1")) == 556 and num(r0.get("atj003")) == 1
        and num(r0.get("atj003_1")) == 30 and num(r0.get("atj004")) == 1
        and num(r0.get("atj004_1")) == 100)
check("Q0-stats-refill", q0ok,
      f"st={st} rows={len(d.get('rows') or [])} 行 9 值 num 归一逐值对拍(atj002_1=556 整型"
      f"精度同 W1·form_2 bind 单行=旧 :49 setDataStore 同态)")

# ══ Q1-Q5 五钻取(旧六函数五文件七位·Q2/Q3 同 REQ flag 双态) ══
st, d1 = api_get(f"/interaction/{R_TB93}", {"store": "v_ab01_tb90_tb93Store",
                                            "page": "1", "pageSize": "200"})
st1b, d1b = api_get(f"/interaction/{R_TB93}", {"store": "v_ab01_tb90_tb93Store",
                                               "atb931": NM1, "page": "1", "pageSize": "200"})
rb1 = (d1b.get("rows") or [{}])[0]
check("Q1-tb93-drill", st == 200 and len(d1.get("rows") or []) == 200 and st1b == 200
      and len(d1b.get("rows") or []) == 1 and str(rb1.get("aab004")) == DW1,
      f"st={st}/{st1b} 无条件腿 rows={len(d1.get('rows') or [])}(满页=视图>=200 行·全量通道活"
      f"=旧 view1 dialogData{{}} 同态)·定向腿(atb931=甲)恰 1 行 aab004={rb1.get('aab004')}"
      f"(弹窗列 atb931/aab004 经 ab01 视图链=run1 缺 ab01 掉行课已修·Q6 两腿形复用)")
st, d2 = api_get(f"/interaction/{R_TB96}", {"store": "tb96Store", "aae002": YM,
                                            "page": "1", "pageSize": "200"})
r2 = (d2.get("rows") or [{}])[0]
check("Q2-tb96-flag0", st == 200 and len(d2.get("rows") or []) == 1
      and num(r2.get("atb961")) == 100 and num(r2.get("atb962")) == 20
      and str(r2.get("atb96z")) == "1",
      f"st={st} rows={len(d2.get('rows') or [])} atb961/962/96z={r2.get('atb961')}/"
      f"{r2.get('atb962')}/{r2.get('atb96z')}(旧 view2 flag:'0' aae002 条件同参)")
st, d3 = api_get(f"/interaction/{R_TB96}", {"store": "tb96Store", "aae002": YM,
                                            "atb96z": "1", "page": "1", "pageSize": "200"})
check("Q3-tb96-flag1", st == 200 and len(d3.get("rows") or []) == 1,
      f"st={st} rows={len(d3.get('rows') or [])}(旧 view8 flag:'1'→and atb96z='1' "
      f"dialog :8-10 同参·同 REQ 双态)")
fx = json.dumps([{"c": "aae136", "o": "ge", "v": "2099-12-01"},
                 {"c": "aae136", "o": "lt", "v": "2100-01-01"}])
st, d4 = api_get(f"/interaction/{R_TB97}", {"store": "tb97Store", "dstatus": "1",
                                            "__fx": fx, "page": "1", "pageSize": "200"})
r4 = (d4.get("rows") or [{}])[0]
check("Q4-tb97-window", st == 200 and len(d4.get("rows") or []) == 1
      and num(r4.get("atb971")) == 555.55 and str(r4.get("dstatus")) == "1",
      f"st={st} rows={len(d4.get('rows') or [])} atb971={r4.get('atb971')}"
      f"(旧 to_date+last_day+1 当月窗=新 __fx ge 月首 lt 次月首同域·typedValue Date 分型)")
st, d5 = api_get(f"/interaction/{R_TB9A}", {"store": "v_tb9aStore", "aae002": YM,
                                            "page": "1", "pageSize": "200"})
r5 = (d5.get("rows") or [{}])[0]
check("Q5-tb9a-drill", st == 200 and len(d5.get("rows") or []) == 1
      and num(r5.get("atb9a1")) == 30 and str(r5.get("atb96z")) == "1"
      and "atb968" not in r5 and "atb969" not in r5,
      f"st={st} rows={len(d5.get('rows') or [])} atb9a1={r5.get('atb9a1')}"
      f" atb96z={r5.get('atb96z')}(V_TB9A aae002 条件)·atb968/969 键缺席="
      f"视图无列恒空=旧同形实证(弹窗两列恒空)")
st, d6 = api_get(f"/interaction/{R_TJ0F1}", {"store": "tj0z4Store", "atj001": "未结算单位",
                                             "aae002": YM, "page": "1", "pageSize": "200"})
rows6 = d6.get("rows") or []
all_un = all(str(r.get("atj001")) == "未结算单位" for r in rows6)
st2, d6b = api_get(f"/interaction/{R_TJ0F1}", {"store": "tj0z4Store",
                                               "atj001": "未结算单位", "aae002": YM,
                                               "atb930": str(U2), "page": "1", "pageSize": "200"})
rb = (d6b.get("rows") or [{}])[0]
check("Q6-tj0f1-drill", st == 200 and all_un and st2 == 200
      and len(d6b.get("rows") or []) == 1 and str(rb.get("atb931")) == NM2
      and str(rb.get("aab004")) == DW2,
      f"st={st} rows={len(rows6)} 全 atj001=未结算单位={all_un}·追加过滤恰 1 行={len(d6b.get('rows') or [])}"
      f" atb931={rb.get('atb931')} aab004={rb.get('aab004')}(旧 dialog :6 条件同参+夹具行内容)")

# ══ W2 缺 prm 腿: POST {} → -1 费用年月格式不正确 零写面 ══
snap_w2 = psql(f"SELECT (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
               f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
st, dw2 = post(f"/proc/{urllib.parse.quote(PROC)}", {})
snap_w2b = psql(f"SELECT (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
                f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
ok_w2 = (st == 200 and dw2.get("appCode") == -1
         and "费用年月格式不正确" in str(dw2.get("errMsg") or "") and snap_w2 == snap_w2b)
check("W2-missing-prm", ok_w2,
      f"st={st} appCode={dw2.get('appCode')} errMsg={str(dw2.get('errMsg'))[:40]}"
      f" 净区计数 {snap_w2}->{snap_w2b}(零写面·prm?:''+'01' parseYmd8 fail 同态)")

# ══ W3 恶形腿: prm="20991X" → 同 -1 同文案 零写面 ══
st, dw3 = post(f"/proc/{urllib.parse.quote(PROC)}", {"prm_aae002": "20991X"})
snap_w3 = psql(f"SELECT (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
               f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
ok_w3 = (st == 200 and dw3.get("appCode") == -1
         and "费用年月格式不正确" in str(dw3.get("errMsg") or "") and snap_w2b == snap_w3)
check("W3-bad-format", ok_w3,
      f"st={st} appCode={dw3.get('appCode')} errMsg={str(dw3.get('errMsg'))[:40]}"
      f" 净区计数 {snap_w2b}->{snap_w3}(零写面·非数字串 parseYmd8 fail 同态)")

# ══ AU audit 留痕(网关 handler 前 audit=每 POST 必痕·失败也痕) ══
au = psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'")
au_w1 = psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'"
             f" AND detail::text LIKE '%{YM}%'")
check("AU-audit-log", int(au) == int(AU0) + 3 and int(au_w1) >= 1,
      f"action 计数={AU0}→{au}(差3=W1/W2/W3 每 POST 均留痕·网关 :23 handler 前)"
      f"·W1 detail 净区月可溯={au_w1}")

# ══ DO 口径数字实拍(tj0z3/tj0z4 PG 侧计算表·GET /sync/tables 实拍不在同步面) ══
census = {
    "tj0z3_total": psql("SELECT count(*) FROM tj0z3"),
    "tj0z3_209912": psql(f"SELECT count(*) FROM tj0z3 WHERE aae002={YM}"),
    "tj0z4_total": psql("SELECT count(*) FROM tj0z4"),
    "tj0z4_209912": psql(f"SELECT count(*) FROM tj0z4 WHERE aae002={YM}"),
    "sync_face_membership": "tj0z3/tj0z4 不在 /sync/tables(2026-12-10 实拍)=无回写覆盖风险",
}
sec("DO_census", census)

# ══ S9 终清(带内定界: 9e7 键域+209912 月界·子先父后) + SWEEP + 真实月域零扰动 + 账平 ══
for sql in [
    f"DELETE FROM tb9a WHERE atb9a0={T9A}",
    f"DELETE FROM tb97 WHERE atb970={T97}",
    f"DELETE FROM tb96 WHERE atb960={T96}",
    f"DELETE FROM tb90 WHERE atb900 IN ({L1},{L2})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U1},{U2})",
    f"DELETE FROM ab01 WHERE aab001={AAB}",
    f"DELETE FROM tj0z3 WHERE aae002={YM}",
    f"DELETE FROM tj0z4 WHERE aae002={YM}",
]:
    r = psql(sql)
    if r.startswith("PGERR"):
        print("S9-cleanup-PGERR:", r)
sweep = psql(f"SELECT (SELECT count(*) FROM tb93 WHERE atb930 IN ({U1},{U2}))"
             f" || '|' || (SELECT count(*) FROM tb90 WHERE atb900 IN ({L1},{L2}))"
             f" || '|' || (SELECT count(*) FROM ab01 WHERE aab001={AAB})"
             f" || '|' || (SELECT count(*) FROM tb96 WHERE atb960={T96})"
             f" || '|' || (SELECT count(*) FROM tb97 WHERE atb970={T97})"
             f" || '|' || (SELECT count(*) FROM tb9a WHERE atb9a0={T9A})"
             f" || '|' || (SELECT count(*) FROM tj0z3 WHERE aae002={YM})"
             f" || '|' || (SELECT count(*) FROM tj0z4 WHERE aae002={YM})")
check("S9-sweep-zero", sweep == "0|0|0|0|0|0|0|0", f"带扫八域残={sweep}")
POST = {n: seqv(n) for n in SEQS}
deltas = {}
for n in SEQS:
    try:
        a, b = int(PRE[n]), int(POST[n])
        if b < a:
            deltas[n] = f"NEGATIVE {a}->{b}"
        elif b != a:
            deltas[n] = f"+{b-a}"
    except ValueError:
        deltas[n] = f"parse:{PRE[n]}->{POST[n]}"
# 预期: audit +3(W1/W2/W3 留痕)·余十一全零(jshzb 消序列=无 seq 调用·夹具 9e7 显式键)
exp = {"wb_audit_log_id_seq": "+3"}
unexpected = {k: v for k, v in deltas.items() if v != exp.get(k, "0") and not v.startswith(("NEG", "parse"))}
check("S9-seq-account", not unexpected,
      "deltas=" + json.dumps(deltas) + (f" 非预期={unexpected}" if unexpected else
      " 全按预期(audit+3+消序列过程余十一零=夹具 9e7 显式键零消耗)"))
sec("S9_seq_deltas", deltas)
T1 = {t: psql(f"SELECT count(*) FROM {t}") for t in T0}
cons = all(T1[t] == T0[t] for t in T0)
check("S9-conservation", cons, f"七表守恒 {T0}->{T1}(夹具 +7-7·净区月计算行 +1/-1 已随 S9 清)")
nz1 = {"tj0z3_non2099": psql(f"SELECT count(*) FROM tj0z3 WHERE aae002<>{YM}"),
       "tj0z4_non2099": psql(f"SELECT count(*) FROM tj0z4 WHERE aae002<>{YM}")}
check("S9-realmonths-undisturbed", nz1 == NZ0,
      f"真实月域零扰动 {NZ0}->{nz1}(jshzb 按月 DELETE+重建只在 209912 净区)")
sec("S9_audit_kept", {"audit_post": psql(f"SELECT count(*) FROM wb_audit_log WHERE action='proc:{PROC}'")})

# ══ 总账 ══
fails = [t for t, ok in _results if not ok]
print(f"\n=== probe331 总账: {len(_results) - len(fails)}/{len(_results)} PASS"
      + (f" FAIL={fails}" if fails else " 零FAIL"))
raise SystemExit(1 if fails else 0)
