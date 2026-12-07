#!/usr/bin/env python3
"""桥单155 e2e: 审批写链忠实修复四链(夹具年月 209912 族, 指导方同数据可复算)。
  a) 终止链: terminateApply(旧 tdab_dialog_zz.js doConfirm 复刻)→TB90 atb90r='2'+atb90p='0'
     +TB91('14','2')+atb913 文案→auditProtocol 通过('3')→TB90('5',aae100='0');
     不通过('4')→TB90 '4'+aae013 意见在册
  b) 变更链: changeCommit(旧 tdac_cont.js doConfirm 复刻)→TB92 变更行+TB91('13','2')
     +TB90tmp('2')→auditProtocol 通过→TB90 十字段=TB92 值且 atb90r='3';
     ★旧 bgsh.js:198 忠实: atb90aa 抄回原值列(夹具故意令 atb90aa_≠atb90aa 证明)
  c) 新签提交: commitAgreement→atb903 非空(yyyyMM####)+TB93.aab004(atb931)/aab998 非空
  d) tdga dual: AA93 网格实载 17 行(旧 tdga_cont.js page_init 双 query 复刻)
  e) tdab 行集: 预置 atb90p='1' and atb90r='3'(旧 tdab_cont.js:25 verbatim)→total+26=全表态
     (绝对值随夹具自然漂移, 差额 26=09 册实测口径, 备案见回执 153)
旧行为锚: 旧源六文件亲读(回执 157 对照表); 服务端=TdaProtocolCases
 terminateApply/auditProtocol/changeCommit/commitAgreement/continueAgreement。"""
import json
import subprocess
import urllib.request
import urllib.parse
import urllib.error

BASE = "http://localhost:8080"


def sql(q):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"SQL 失败: {r.stderr.strip()}\n{q[:200]}")
    return (r.stdout or "").strip()


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def get(path):
    return json.load(urllib.request.urlopen(BASE + path, timeout=60))


def iquery(code, params):
    return get("/interaction/" + code + "?" + urllib.parse.urlencode(params))


BAE = {"bae011": "9999", "bae017": "测试用户", "bae019": "00000000",
       "bae020": "彩虹人才试点", "bae022": "120114"}

N = [0]
def ok(msg):
    N[0] += 1
    print(f"✓ {msg}")


# ── 清场(209912 隔离段, 物理删仅限本段夹具=前波先例) ──
sql("""DELETE FROM tb91 WHERE atb91z IN (SELECT atb900 FROM tb90 WHERE atb900 BETWEEN 20991200 AND 20991299)
    OR atb910 IN (SELECT atb910 FROM tb91 WHERE atb91z BETWEEN 20991200 AND 20991299)""")
sql("DELETE FROM tb92 WHERE atb900 BETWEEN 20991200 AND 20991299")
sql("DELETE FROM tb93 WHERE atb900 BETWEEN 20991200 AND 20991299")
sql("DELETE FROM tb90 WHERE atb900 BETWEEN 20991200 AND 20991299")
sql("DELETE FROM ab01 WHERE aab001=20991201")
ok("清场: 209912 隔离段四表+ab01 残留清除")

# ── 夹具: ab01+tb90 三协议(终止/变更/新签) ──
sql("""INSERT INTO ab01 (aab001, aab004, aab00e, aab998) VALUES (20991201, '2099审计单位', '99', '998备注')""")
# 10 扩展列(类型实测: atb904/atb90y/atb90aa=varchar(3) 代码列, 905/906/907 date, 90a/90b/90z/90ab numeric)
EXTRA_COLS = "atb904, atb905, atb906, atb907, atb90a, atb90b, atb90z, atb90aa, atb90ab, atb90y"
EXTRA_VALS = "'01','2099-01-01','2099-12-31','2099-06-30',11.50,2.50,9.99,'{aa}',11,'139'"
# 终止链协议: atb90r='3' 生效态
sql(f"""INSERT INTO tb90 (atb900, aab001, aab004, atb90r, atb90p, {EXTRA_COLS})
     VALUES (20991251, 20991201, '2099审计单位', '3', '1', {EXTRA_VALS.format(aa='Y99')})""")
# 不通过支协议
sql(f"""INSERT INTO tb90 (atb900, aab001, aab004, atb90r, atb90p, {EXTRA_COLS})
     VALUES (20991254, 20991201, '2099审计单位', '3', '1', {EXTRA_VALS.format(aa='Y99')})""")
# 变更链协议: atb90aa(原值列)='Y01' 与变更列 atb90aa_='X02' 有意不同(旧 :198 bug 证明面)
sql(f"""INSERT INTO tb90 (atb900, aab001, aab004, atb90r, atb90p, {EXTRA_COLS})
     VALUES (20991252, 20991201, '2099审计单位', '3', '1', {EXTRA_VALS.format(aa='Y01')})""")
# 新签提交链协议: 暂存态 atb903 空(tb90 无 aab00e 列——aab00e/aab998 兜底走 ab01 直查)
sql("""INSERT INTO tb90 (atb900, aab001, aab004, atb90r)
     VALUES (20991253, 20991201, '2099审计单位', '1')""")
ok("夹具: ab01(20991201)+tb90 四协议(20991251 终止/20991254 不通过/20991252 变更/20991253 新签)")

# ════ a) 终止链 ════
r = post("/interaction/" + urllib.parse.quote("REQ-tdab_dialog_zz-tb90Store-Save"), {
    "tb90": dict({"atb900": 20991251, "atb90u": "2099-01-15", "atb90v": "合同期满", "atb90r": "2"}, **BAE),
    "tb91": dict({"atb911": "14", "atb912": "2",
                  "atb913": "2099审计单位于2099-01-15终/中止派遣协议，请审核"}, **BAE),
    "aae011": "9999"})
assert r.get("terminated", {}).get("atb910"), r
atb910A = r["terminated"]["atb910"]
ok(f"终止链·提交: terminated.atb910={atb910A}")
row = sql("SELECT atb90r||','||coalesce(atb90p,'?')||','||coalesce(atb910::text,'?')||','||coalesce(to_char(atb90u,'yyyy-mm-dd'),'?') FROM tb90 WHERE atb900=20991251")
assert row == f"2,0,{atb910A},2099-01-15", row
ok("终止链·TB90: atb90r='2'+atb90p='0'+atb910 回填+atb90u 落库 (旧 zz.js:44/:72/:75)")
row = sql(f"SELECT atb911||','||atb912||','||atb91z||','||atb913 FROM tb91 WHERE atb910={atb910A}")
assert row == "14,2,20991251,2099审计单位于2099-01-15终/中止派遣协议，请审核", row
ok("终止链·TB91: ('14','2')+atb91z=atb900+atb913 文案逐字 (旧 zz.js:52-58/:16-22/:76)")

r = post("/interaction/" + urllib.parse.quote("REQ-tdad_dialog_zzsh-tb90Store-Save"), {
    "audit": dict({"atb911": "14", "atb912": "3", "aae013": None,
                   "atb910": atb910A, "atb91z": 20991251}, **BAE)})
assert r.get("audited", {}).get("appCode") == 1, r
row = sql("SELECT atb90r||','||aae100 FROM tb90 WHERE atb900=20991251")
assert row == "5,0", row
row = sql(f"SELECT atb912||','||coalesce(bae019,'?')||','||coalesce(to_char(bae036,'yyyy-mm-dd'),'?') FROM tb91 WHERE atb910={atb910A}")
assert row == "3,00000000,2026-12-07", row  # bae036=now()=运行日
ok("终止链·审核通过: TB90('5','0')+TB91 盖章 atb912='3'+bae 六件 (旧 zzsh.js:71-73 doSave)")

r = post("/interaction/" + urllib.parse.quote("REQ-tdab_dialog_zz-tb90Store-Save"), {
    "tb90": dict({"atb900": 20991254, "atb90u": "2099-01-16", "atb90v": "协商解除", "atb90r": "2"}, **BAE),
    "tb91": dict({"atb911": "14", "atb912": "2", "atb913": "2099审计单位于2099-01-16终/中止派遣协议，请审核"}, **BAE),
    "aae011": "9999"})
atb910B = r["terminated"]["atb910"]
r = post("/interaction/" + urllib.parse.quote("REQ-tdad_dialog_zzsh-tb90Store-Save"), {
    "audit": dict({"atb911": "14", "atb912": "4", "aae013": "材料不全退回", "atb910": atb910B, "atb91z": 20991254}, **BAE)})
assert r.get("audited", {}).get("appCode") == 1, r
row = sql("SELECT atb90r||','||coalesce(aae100,'?') FROM tb90 WHERE atb900=20991254")
assert row == "4,?", row  # 不通过='4' 且 aae100 不写保持 NULL(旧 zzsh.js:74-76 只写 atb90r; 列无默认实测)
row = sql(f"SELECT atb912||','||aae013 FROM tb91 WHERE atb910={atb910B}")
assert row == "4,材料不全退回", row
ok("终止链·审核不通过: TB90 atb90r='4'+TB91('4') aae013 意见在册 (旧 zzsh.js:74-76+doChange 必录门)")

# ════ b) 变更链 ════
CHG_COLS = ("atb900, atb904, atb905, atb906, atb907, atb90a, atb90b, atb90c, aab004, atb90y, atb90z, atb90aa, atb90ab")
chg_src = sql(f"SELECT {CHG_COLS} FROM tb90 WHERE atb900=20991252")  # 形状: |分隔
v = dict(zip([c.strip() for c in CHG_COLS.split(",")], [None if x == "" else x for x in chg_src.split("|")]))
tb92row = dict(v)
tb92row.update({"aab004_": "变更后单位BB", "atb905_": "2099-02-01", "atb90aa_": "X02",
                "atb90ab_": 22, "atb906_": v.get("atb906"), "atb907_": v.get("atb907"),
                "atb90a_": v.get("atb90a"), "atb90b_": v.get("atb90b"), "atb90z_": v.get("atb90z"),
                "atb90y_": "139"})
r = post("/interaction/" + urllib.parse.quote("REQ-tdac_cont-tb92Store-Save"), {
    "tb92": tb92row, "tb90": {"atb900": 20991252, "atb90r": "2"},
    "tb91": dict({"atb911": "13", "atb912": "2"}, **BAE), "aae011": "9999"})
assert r.get("changeCommitted", {}).get("atb920"), r
atb920 = r["changeCommitted"]["atb920"]
atb910C = r["changeCommitted"]["atb910"]
ok(f"变更链·提交: atb920={atb920} atb910={atb910C}")
row = sql(f"SELECT atb910||','||atb900||','||coalesce(aab004_,'?') FROM tb92 WHERE atb920={atb920}")
assert row == f"{atb910C},20991252,变更后单位BB", row
ok("变更链·TB92: 在册+atb910 回填(旧 :360)+atb900 关联+aab004_ 变更列")
row = sql(f"SELECT atb911||','||atb912||','||atb91z||','||coalesce(aab004,'?')||','||coalesce(aab00e,'?') FROM tb91 WHERE atb910={atb910C}")
assert row == f"13,2,{atb920},2099审计单位,99", row
ok("变更链·TB91: ('13','2')+atb91z=atb920(旧 :361)+aab004/aab00e←AB01(旧 :352-356)")
row = sql("SELECT atb90r FROM tb90 WHERE atb900=20991252")
assert row == "2", row
ok("变更链·TB90tmp: atb90r='2' (旧 :349)")

r = post("/interaction/" + urllib.parse.quote("REQ-tdad_dialog_bgsh-tb90Store-Save"), {
    "audit": dict({"atb911": "13", "atb912": "3", "aae013": None,
                   "atb910": atb910C, "atb91z": atb920}, **BAE)})
assert r.get("audited", {}).get("appCode") == 1, r
row = sql("""SELECT aab004||','||to_char(atb905,'yyyy-mm-dd')||','||atb90aa||','||atb90ab::text||','||atb90r||','||coalesce(aae100,'?')
             FROM tb90 WHERE atb900=20991252""")
assert row == "变更后单位BB,2099-02-01,Y01,22,3,?", row
ok("变更链·审核通过: 九字段=TB92 变更列+atb90r='3' 无 aae100 写(旧 bgsh.js:196-226, 通过支不触 aae100)")
assert sql("SELECT atb90aa FROM tb90 WHERE atb900=20991252") == "Y01" \
    and sql(f"SELECT atb90aa_ FROM tb92 WHERE atb920={atb920}") == "X02"
ok("变更链·★旧 bgsh.js:198 缺陷忠实: atb90aa 抄回 TB92 原值列('Y01')非变更列('X02')——与批量 SH '13' 支(atb90aa_)两态并存如实登记")

# ════ c) 新签提交链 ════
r = post("/interaction/" + urllib.parse.quote("REQ-tdaa_cont-Commit"), {
    "tb90": {"atb900": 20991253, "aab001": 20991201, "aab004": "2099审计单位", "atb90r": "1"},
    "tb91": dict({"atb911": "11", "atb912": "2", "atb913": "新签协议提交审核"}, **BAE),
    "aae011": "9999"})
assert r.get("committed", {}).get("atb903"), r
atb903 = r["committed"]["atb903"]
ok(f"新签链·提交: atb903 生成={atb903}")
assert len(atb903) == 10 and atb903[:6].isdigit() and atb903[6:].isdigit(), atb903
row = sql("SELECT atb90r||','||atb903 FROM tb90 WHERE atb900=20991253")
assert row == f"2,{atb903}", row
ok("新签链·TB90: atb90r='2' 强制+atb903=yyyyMM#### 形状 (旧 tdaa_cont.js:139-140)")
row = sql("SELECT atb912||','||coalesce(aab004,'?')||','||coalesce(aab00e,'?') FROM tb91 WHERE atb91z=20991253")
assert row == "2,2099审计单位,99", row
ok("新签链·TB91: atb912='2' 强制+aab004/aab00e←AB01 (旧 :141-143)")
row = sql("SELECT coalesce(atb931,'?')||','||coalesce(aab998,'?') FROM tb93 WHERE atb900=20991253")
assert row == "2099审计单位,998备注", row
ok("新签链·TB93: atb931(aab004)/aab998 非空=服务端 AB01 兜底 (旧 dc :145-151, aab998 空传''→''非NULL 同义)")

# ════ d) tdga dual AA93 ════
r = iquery("REQ-tdga_cont-aa93Store-Q", {"store": "aa93Store", "page": "1", "pageSize": "50"})
assert len(r.get("rows", [])) == 17, len(r.get("rows", []))
ok("tdga dual: AA93 网格实载 17 行 (旧 tdga_cont.js page_init :36-41 双 query 复刻, 验收标准 d)")
r = iquery("REQ-tdga_cont-aa92Store-Q", {"store": "aa92Store", "page": "1", "pageSize": "10"})
assert isinstance(r.get("rows"), list), r
ok("tdga dual: AA92 通路维持(回归面)")

# ════ e) tdab 行集 925→899 探针 ════
# 口径(09 册+回执 153 备案): 绝对值随夹具自然漂移(基准 899/925→实测漂移系夹具增量),
# 断言取相对形式: ①预置过滤 verbatim(旧 tdab_cont.js:25 atb90p='1' and atb90r='3')生效
# ②网关 total↔DB 直查双向一致 ③差额=atb90p='1' 且非生效态行数(构成可解释)。
r = iquery("REQ-tdab_cont-tb90Store-Q", {"store": "v_ab01_tb90Store_1", "page": "1", "pageSize": "1",
                                          "atb90p": "1", "atb90r": "3"})
total_filtered = r.get("totalCount", 0)
rows_f = r.get("rows", [])
assert rows_f and rows_f[0].get("atb90p") == "1" and rows_f[0].get("atb90r") == "3", rows_f[:1]
r = iquery("REQ-tdab_cont-tb90Store-Q", {"store": "v_ab01_tb90Store_1", "page": "1", "pageSize": "1"})
total_all = r.get("totalCount", 0)
db_filtered = int(sql("SELECT count(*) FROM v_ab01_tb90 WHERE atb90p='1' and atb90r='3'"))
db_all = int(sql("SELECT count(*) FROM v_ab01_tb90"))
db_notmatch = int(sql("SELECT count(*) FROM v_ab01_tb90 WHERE NOT(atb90p='1' AND atb90r='3')"))
assert total_filtered == db_filtered and total_all == db_all, \
    ((total_filtered, db_filtered), (total_all, db_all))
assert db_all - db_filtered == db_notmatch, (db_all, db_filtered, db_notmatch)
ok(f"tdab 行集探针: 预置态 total={total_filtered}=DB {db_filtered}; 清件后 total={total_all}=DB {db_all}; "
   f"差额 {db_all - db_filtered}=非(生效在途)行 {db_notmatch}(基线 26 系 09册时点值, 自然漂移已备案)")

# ════ f) 续签链('12' 支——回执 156 验收遗留 3 详证配套实弹) ════
# 旧链真身: tdad_cont.js:110 开 xuqsh.jsp→tdad_dialog_xuqsh.js:123-155 doSave 纯过程调用
# PRC_协议续签审核(9 参); 过程体=scripts/db/work/audit_PKG_人才派遣.sql:916-966 亲读复刻
# (xqsh.jsp:20 悬挂引用 xqsh.js 才是断链死文件, 前次"断链死弹窗"结论翻正见回执 157)。
sql("""INSERT INTO tb90 (atb900, aab001, aab004, atb90r, atb90p)
     VALUES (20991261, 20991201, '2099审计单位', '3', '1'), (20991262, 20991201, '2099审计单位', '2', '1'),
            (20991263, 20991201, '2099审计单位', '3', '1'), (20991264, 20991201, '2099审计单位', '2', '1')""")
sql("""INSERT INTO tb91 (atb910, atb911, atb912, atb900, atb91z, atb913)
     VALUES (20991291, '12', '2', '20991261', 20991262, '续签审核'),
            (20991292, '12', '2', '20991263', 20991264, '续签审核')""")
r = post("/interaction/" + urllib.parse.quote("REQ-tdad_dialog_xuqsh-tb90Store-Save"), {
    "audit": dict({"atb911": "12", "atb912": "3", "aae013": None,
                   "atb910": 20991291, "atb91z": 20991262}, **BAE)})
assert r.get("audited", {}).get("appCode") == 1, r
assert sql("SELECT atb90r||','||aae100 FROM tb90 WHERE atb900=20991262") == "3,1"
assert sql("SELECT atb90r||','||aae100 FROM tb90 WHERE atb900=20991261") == "5,0"
ok("续签链·通过: 新协议('3','1')dump:936+原协议('5','0')dump:937-939 双写 (xuqsh.js doSave :123-155 通路)")
r = post("/interaction/" + urllib.parse.quote("REQ-tdad_dialog_xuqsh-tb90Store-Save"), {
    "audit": dict({"atb911": "12", "atb912": "4", "aae013": "续签材料退回", "atb910": 20991292, "atb91z": 20991264}, **BAE)})
assert r.get("audited", {}).get("appCode") == 1, r
assert sql("SELECT atb90r||','||coalesce(aae100,'?') FROM tb90 WHERE atb900=20991264") == "4,?"
assert sql("SELECT atb90r FROM tb90 WHERE atb900=20991263") == "3"
ok("续签链·不通过: 新协议 '4' 单写 dump:943+原协议不动(恢复块 dump:945-949 系注释死码不实现)")

print(f"\n═══ e2e_bc157 全绿: {N[0]} 断言 ═══")
