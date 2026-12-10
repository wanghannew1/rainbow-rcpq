# -*- coding: utf-8 -*-
"""单325 池④波10·I009 P4 tdbl 调转操作整面 双层实弹第一层(写面探针)。

定谳前提(勘A 实录 work/ddcp325/325_kanA_tdbl_src.log·tdbl_cont.js 365 行亲读):
  doConfirm :64-119 全链: atb930_new 门「请选择目标结算单元!」(:116 半角)→cnt 门「无可提交
  数据!」(:112 半角)→hql "select atb931 from V_AB01_TB93 where atb930 =  "+atb930_new(:70
  两空格拼串)→confirm「是否确定调转？」(:75)→atb913 拼串两形(:79 cnt>1『aac003等以上cnt名
  员工于sysdate申请从【userStore.atc90x】调转到【tb93Store_new.atb931】,请审核』半角逗号/
  :83 cnt=1 同构无『等以上』)→atc900 "$"串(:88-92)→atb900=userStore.atb930+";"+atb930_new
  (:97 分号串)→REQ-047bd90ca8f54b798ed71d49ba3fab1e save(:98·dc parameters 嵌套=律⑬)→
  alert「您当前申请的《员工调转结算单元审核》已经提交成功，请等待审核！」(:101 全角叹号)→
  resetForm2(:321-351 活块=右单元/右网格/tb91 重置·左网格不动)。
  穿梭四键: doToNew :160-187(同单元门 :164 先→new 门 :184→空选 :180)/doToNewAll :189-216
  (:190/:213/:209)/doToOld :121-138(:135)/doToOldAll :140-157(:154)·六门 verbatim。
  doSelectTb93Old :218-229: userStore.atb930/atc90x 回填+doQueryTc90ForOld 自动查(:227)。
  doQueryTc90ForOld :231-258: 必选门「请先选择原结算单元!」(:236 半角)。

新端落码(query.js bl 页签·325 批):
  - 调转前单元=fields unit 下拉(unitFilter leader 同款·选中即查=doSelectTb93Old 同构)·
    必选门「请先选择原结算单元!」load() 特判 verbatim;
  - 左网格=通用网格加 bl 勾选列(旧 SelectionManager 多选同形)+右网格 bl.newRows 本地行集;
  - 穿梭四键六门 verbatim+行迁移=concat/filter(旧 addRow(getData())+deleteSelectedRows/
    deleteAllRows 同构);
  - blConfirm: atb931=下拉行同源(旧 hql V_AB01_TB93 无 registry REQ→通路替换申报)·atb913
    拼串两形 verbatim·atb900 分号串·REQ-047bd90c→网关 archiveForTransfer(旧 dc 嵌套
    atc900="$"串→新 atc900s 数组=通路形变申报·06册 8091 重放同族已验);
  - TB91 申请信息面板 4 字段全只读(旧 jsp :173/:179/:187/:193 readonly 同形)。

判据:
  - Q1 bl 查询腿: GET QCODE store=tc90Store_old atb930=<夹具源单元>→夹具 TC90 行精确回
    (tc90Store_old 元数据路由=表 TC90·xa-metadata.json 203 列 pk=atc900 在册);
  - W1 提交腿: POST SCODE {atc900s:[...], atb930, tb91 定串}→archived=1+atb910 回显→
    psql 读回: tb91(atb911='26'/atb912='2'/atb913=定串/atb900='旧;新' 分号串精确/atb931=
    目标名/aae036=定串) + tc90_list 克隆行(atb910=响应值/atb90r='2'/aae100='0'/atb930=
    目标单元/atc90x=目标名[批次覆盖实证]/atc900=源键[反射复制]);
  - W2 缺参腿: atc900s 缺→-30001 零写面(网关 :427 分支守卫);
  - W3 TB93 不存在腿: atb930 带外→异常零写面(事务回滚·audit 留痕在 resolve 前如实);
  - AU audit: action='interaction:REQ-047bd90c...' delta=+3(W1/W2/W3 每 POST 均留痕·
    GET 零留痕·321 课守卫拦也留痕同族);
  - DO 口径数字实拍(回执 TB93/TB91/TC90_LIST 同步面口径专段·候裁不预裁=TB99 同案形)。

夹具: TB93×2(atb930=900000901 源/900000902 目标·9e7 显式键域)+TC90×1(atc900=900000903
  ·9e7·atb930=源单元)。TB91/TC90_LIST 由服务端序列发号(seq_tb91_atb910/seq_tc90_list_ikey
  ·allocationSize 1·TB91.kt :13-14/TC90_LIST.kt :13-14 实锚)——delta 如实申报非零。
S0 批始重入自清(四表带内定界·子先父后)+带内净空断言+S9 终清+SWEEP 带扫全零+守恒。
"""
import json
import subprocess
import urllib.parse
import urllib.request

BASE = "http://localhost:8080"
QCODE = "REQ-3d16cfb28ee6419a821b1b43f255eb0a"
SCODE = "REQ-047bd90ca8f54b798ed71d49ba3fab1e"
U_OLD = 900000901          # TB93 夹具·调转前(源)单元键
U_NEW = 900000902          # TB93 夹具·调转后(目标)单元键
TC_KEY = 900000903         # TC90 夹具合同键(9e7 显式·零 seq_tc90_atc900 消耗)
OLD_NAME = "探测调转源单元325"
NEW_NAME = "探测调转目标单元325"
OPER = "jiaq"
FIX_TS = "2026-12-10 10:00:00"   # tb91.aae036 定串(确定性重放·LocalDateTime 空格形 323 先例)
AAC003 = "探测调转员325"
# atb913 定串=旧 :83 cnt=1 形 verbatim(半角逗号「,请审核」·旧 :78 sysdate yyyy-MM-dd)
ATB913 = AAC003 + "于2026-12-10申请从【" + OLD_NAME + "】调转到【" + NEW_NAME + "】,请审核"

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

# ══ S0 批始: 四表重入自清(子先父后·带内 [900000900,900001000) 定界) + 净空 + seq_snap ══
for sql in [
    f"DELETE FROM tc90_list WHERE atb930 IN ({U_OLD},{U_NEW}) OR atb900 IN ('{U_OLD}','{U_NEW}')",
    f"DELETE FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({TC_KEY}) OR atb930 IN ({U_OLD},{U_NEW})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW})",
]:
    r = psql(sql)
    if r.startswith("PGERR"):
        print("S0-cleanup-PGERR:", r)
band = psql(f"SELECT (SELECT count(*) FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW}))"
            f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({TC_KEY}))"
            f" || '|' || (SELECT count(*) FROM tb91 WHERE atb900='{U_OLD};{U_NEW}')"
            f" || '|' || (SELECT count(*) FROM tc90_list WHERE atb930 IN ({U_OLD},{U_NEW}))")
check("S0-band-clear", band == "0|0|0|0", f"带内四表残={band}(净空·撞带 fail-fast)")

SEQS = ["seq_tb91_atb910", "seq_tc90_list_ikey", "seq_tc90_atc900", "seq_tc93_atc930",
        "seq_tb99_atb990", "wb_audit_log_id_seq", "seq_tb96_atb960", "seq_tb97_atb970",
        "seq_tb9a_atb9a0", "seq_aa04_aaa040", "seq_sys_baz001", "seq_sys_baz002"]
def seqv(n):
    return psql(f"SELECT last_value FROM {n}")
PRE = {n: seqv(n) for n in SEQS}
T0 = {t: psql(f"SELECT count(*) FROM {t}") for t in ["tb93", "tc90", "tb91", "tc90_list"]}
AU0 = psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{SCODE}'")
sec("S0_seq_snap", PRE)
sec("S0_guard", {"tables_T0": T0, "audit_pre": AU0})

# ══ S1 夹具: TB93×2(源/目标单元) + TC90×1(挂源单元合同行) ══
fix_sqls = [
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U_OLD}, '{OLD_NAME}', '900000904', 900000909)",
    f"INSERT INTO tb93 (atb930, atb931, atb900, aab001) VALUES ({U_NEW}, '{NEW_NAME}', '900000905', 900000909)",
    f"INSERT INTO tc90 (atc900, atb930, atc90x, aac003) VALUES ({TC_KEY}, {U_OLD}, '{OLD_NAME}', '{AAC003}')",
]
ok_ins = True
for sql in fix_sqls:
    r = psql(sql)
    if r.startswith("PGERR"):
        ok_ins = False
        print("S1-PGERR:", r)
got = psql(f"SELECT (SELECT count(*) FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW}))"
           f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900={TC_KEY})")
check("S1-fixtures-inserted", ok_ins and got == "2|1",
      f"tb93|tc90 带内行={got}(预期 2|1)")

# ══ Q 腿: bl 查询腿通道(tc90Store_old→TC90 表·atb930 等值=旧 con "  atb930=" 同效) ══
st, d = api_get(f"/interaction/{QCODE}", {"store": "tc90Store_old", "atb930": str(U_OLD),
                                          "page": "1", "pageSize": "10"})
rows = d.get("rows") or []
hit = [r for r in rows if str(r.get("atc900")) == str(TC_KEY)]
check("Q1-bl-query-leg", st == 200 and d.get("store") == "tc90Store_old"
      and len(hit) == 1 and str(hit[0].get("aac003")) == AAC003,
      f"st={st} store={d.get('store')} rows={len(rows)} 夹具行命中={len(hit)}"
      f" aac003={(hit[0].get('aac003') if hit else '-')}(旧 :239 con atb930= 同效·:236 必选门=ui 层验)")

# ══ W1 提交腿(tb91 定串 payload=同数据复算锚) ══
tb91_row = {
    "atb911": "26", "atb912": "2", "atb913": ATB913,
    "atb931": NEW_NAME,                       # 旧 :85 setItemValue("atb931", vl[1])
    "atb900": f"{U_OLD};{U_NEW}",             # 旧 :97 分号串
    "aae019": OPER, "aae020": OPER, "aae036": FIX_TS,   # resetForm 预置五件族(:336-342)
}
st, dw = post(f"/interaction/{SCODE}", {"atc900s": [TC_KEY], "atb930": str(U_NEW),
                                        "tb91": tb91_row, "aae011": OPER})
# 响应形制实锚(run1): {"interaction":..., "archived":{"archived":1,"atb930":...,"atb910":N}}
# =网关把 archiveForTransfer 返回 map 整体挂 "archived" 键下(嵌套)——run1 探针顶层取=形制
# 错非产品缺陷(run1 实录在档)
arch = dw.get("archived") if isinstance(dw, dict) else None
archived = arch.get("archived") if isinstance(arch, dict) else None
atb910 = (arch.get("atb910") if isinstance(arch, dict) else None)
check("W1-submit-response", st == 200 and archived == 1 and atb910,
      f"st={st} resp={json.dumps(dw, ensure_ascii=False)[:200]}"
      f"(archived=1+atb910 回显·06册律⑭旧侧不回显→新网关回显=通路形变申报面)")
tb91_db = psql(f"SELECT atb911, atb912, atb913, atb931, atb900, aae019, aae020, "
               f"to_char(aae036,'YYYY-MM-DD HH24:MI:SS') FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'")
check("W1-tb91-db", tb91_db == f"26|2|{ATB913}|{NEW_NAME}|{U_OLD};{U_NEW}|{OPER}|{OPER}|{FIX_TS}",
      f"tb91={tb91_db[:160]}(atb913 定串/atb900 分号串/atb912 服务端硬覆盖 '2' 逐列验真)")
clone_db = psql(f"SELECT atc900, atb910, atb90r, aae100, atb930, atc90x FROM tc90_list "
                f"WHERE atb910={atb910} AND atb930={U_NEW}" if atb910 else "SELECT 'n/a'")
check("W1-clone-db", clone_db == f"{TC_KEY}|{atb910}|2|0|{U_NEW}|{NEW_NAME}",
      f"克隆行={clone_db}(反射复制 atc900=源键·atb90r='2'/aae100='0' 原文覆盖·atb930/atc90x="
      f"批次覆盖实证·06册 06 :9 克隆行同面)")

# ══ W2 缺参腿: atc900s 缺→-30001 零写面(网关 :427-429 守卫) ══
pre_w2 = psql(f"SELECT count(*) FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'")
st, dw2 = post(f"/interaction/{SCODE}", {"atb930": str(U_NEW), "tb91": tb91_row,
                                         "aae011": OPER})
post_w2 = psql(f"SELECT count(*) FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'")
err_code = dw2.get("code") if isinstance(dw2, dict) else None
check("W2-missing-atc900s", st == 200 and err_code == -30001 and pre_w2 == post_w2,
      f"st={st} code={err_code} tb91 计数 {pre_w2}->{post_w2}(零写面·文案={str(dw2)[:60]})")

# ══ W3 TB93 不存在腿: atb930 带外→异常零写面(事务回滚·tb91 persist 一并回滚) ══
pre_w3 = psql(f"SELECT count(*) FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'")
st, dw3 = post(f"/interaction/{SCODE}", {"atc900s": [TC_KEY], "atb930": "899999901",
                                         "tb91": tb91_row, "aae011": OPER})
post_w3 = psql(f"SELECT count(*) FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'")
cl3 = psql(f"SELECT count(*) FROM tc90_list WHERE atb930=899999901")
ok_w3 = (st >= 400 or (isinstance(dw3, dict) and ("error" in dw3 or dw3.get("code")))) \
        and pre_w3 == post_w3 and cl3 == "0"
check("W3-tb93-missing", ok_w3,
      f"st={st} resp={json.dumps(dw3, ensure_ascii=False)[:120]}"
      f" tb91 {pre_w3}->{post_w3} 带外克隆={cl3}(零写面=事务回滚·@Transactional)")

# ══ AU audit 留痕(留痕不清场·317/321 先例·delta=POST 数含守卫拦=321 课) ══
au = psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{SCODE}'")
au_w1 = psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{SCODE}' "
             f"AND detail::text LIKE '%{U_NEW}%'")
check("AU-audit-log", int(au) == int(AU0) + 3 and int(au_w1) >= 1,
      f"action 计数={AU0}→{au}(差3=W1/W2/W3 每 POST 均留痕·GET 零留痕·守卫拦也留痕 321 课)"
      f"·W1 atb930 目标键可溯={au_w1}")

# ══ DO 口径数字实拍(TB93/TB91/TC90_LIST 同步面口径·回执专段候裁不预裁=TB99 同案形) ══
census = {
    "tb93_total": psql("SELECT count(*) FROM tb93"),
    "tb93_pg_native_ge_1e7": psql("SELECT count(*) FROM tb93 WHERE atb930>=10000000"),
    "tb91_total": psql("SELECT count(*) FROM tb91"),
    "tb91_pg_native_ge_1e7": psql("SELECT count(*) FROM tb91 WHERE atb910>=10000000"),
    "tc90_list_total": psql("SELECT count(*) FROM tc90_list"),
    "tc90_list_atb910_ge_1e7": psql("SELECT count(*) FROM tc90_list WHERE atb910>=10000000"),
}
sec("DO_census", census)

# ══ S9 终清(子先父后) + SWEEP 全零 + seq 账平 + 守恒 ══
for sql in [
    f"DELETE FROM tc90_list WHERE atb930 IN ({U_OLD},{U_NEW}) OR atb900 IN ('{U_OLD}','{U_NEW}')",
    f"DELETE FROM tb91 WHERE atb900='{U_OLD};{U_NEW}'",
    f"DELETE FROM tc90 WHERE atc900 IN ({TC_KEY}) OR atb930 IN ({U_OLD},{U_NEW})",
    f"DELETE FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW})",
]:
    r = psql(sql)
    if r.startswith("PGERR"):
        print("S9-cleanup-PGERR:", r)
sweep = psql(f"SELECT (SELECT count(*) FROM tb93 WHERE atb930 IN ({U_OLD},{U_NEW}))"
             f" || '|' || (SELECT count(*) FROM tc90 WHERE atc900 IN ({TC_KEY}))"
             f" || '|' || (SELECT count(*) FROM tb91 WHERE atb900='{U_OLD};{U_NEW}')"
             f" || '|' || (SELECT count(*) FROM tc90_list WHERE atb930 IN ({U_OLD},{U_NEW}))")
check("S9-sweep-zero", sweep == "0|0|0|0", f"带扫四表残={sweep}")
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
# 预期: tb91 +2(W1 persist 发号 1+W3 异常回滚耗号 1——序列非事务回滚物·305 课如实分记)
# ·tc90_list_ikey +1(克隆行·W3 在 TB93 查失败前未及克隆)·audit +3(W1-W3 留痕)·余九零
exp = {"seq_tb91_atb910": "+2", "seq_tc90_list_ikey": "+1", "wb_audit_log_id_seq": "+3"}
unexpected = {k: v for k, v in deltas.items() if v != exp.get(k, "0") and not v.startswith(("NEG", "parse"))}
check("S9-seq-account", not unexpected,
      "deltas=" + json.dumps(deltas) + (f" 非预期={unexpected}" if unexpected else
      " 全按预期(tb91+2[W1 发号+W3 回滚耗号·序列非事务回滚物]+list_ikey+1+audit+3+canonical 九零)"))
sec("S9_seq_deltas", deltas)
T1 = {t: psql(f"SELECT count(*) FROM {t}") for t in ["tb93", "tc90", "tb91", "tc90_list"]}
cons = all(T1[t] == T0[t] for t in T0)
check("S9-conservation", cons, f"四表守恒 {T0}->{T1}(夹具 +3-3+服务端 +2-2)")
sec("S9_audit_kept", {"audit_post": psql(f"SELECT count(*) FROM wb_audit_log WHERE action='interaction:{SCODE}'")})

# ══ 总账 ══
fails = [t for t, ok in _results if not ok]
print(f"\n=== probe325 总账: {len(_results) - len(fails)}/{len(_results)} PASS"
      + (f" FAIL={fails}" if fails else " 零FAIL"))
raise SystemExit(1 if fails else 0)
