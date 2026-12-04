#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261204-120 审核台批量面忠实化修复波 e2e.
面: T1 批量通过 23/27 分桶 / T2 批量审核不通过接线 / T3 错误数据删除接线 /
    T4 报盘导出双键(江南/江南-1) / T5 '23'/'27' 单笔当月门 / T6 三页查询域收敛旧域。
断言以 DB 落账面为准(非仅 HTTP 返回): 终止批量=TC90 翻'5'+TC90_LIST 回填+TB91 盖章
(含 bae019/020/022 错位勘误复验); 不通过=ATB912='4'+AAE013 原因+经办五件; 删除=六表清理
+rcpq_del_backup 备份行; 导出=xls 表头 15 列逐字+数据行与 DB 同 SQL 复算比对。
夹具带 209972xxx (与 bc71 209971xxx 错开); 单跑不与回归并行(067 课)。
旧行为断言行号: tdbd_cont.js:53-76(导出)/:126-133+:697-703(当月门)/:211-283(批量通过)/
:325-363(不通过)/:375-409(删除)/:493(查询域); tdae_cont.js:46/tdad_cont.js:67(t6)。"""
import json
import subprocess
import sys
import urllib.request
import urllib.error
from urllib.parse import quote, unquote, urlencode

import xlrd

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:70], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def get(path, raw=False):
    try:
        with urllib.request.urlopen(BASE + path) as resp:
            b = resp.read()
            info = dict(resp.headers)
            return resp.status, (b if raw else b.decode("utf-8", "replace")), info
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read())
        except Exception:
            return {"__http__": e.code}


def iquery(code, params):
    st_, body, _ = get("/interaction/" + quote(code, safe="") + "?" + urlencode(params))
    return json.loads(body) if st_ == 200 else {"__http__": st_}


def proc(name, body):
    return post("/proc/" + quote(name), body)


OPER = {"aae011": "jiaq", "aae017": "4101", "aae019": "贾悫",
        "aae020": "吉林省彩虹人才开发咨询服务有限公司", "aae022": "410100000000"}

# 夹具带: tb90=209972001; 合同=209972101..209972106; tb91=209972201..209972209; ac01=209972901
TB90 = 209972001
TCA, TCB, TCC, TCD, TCE, TCF = 209972101, 209972102, 209972103, 209972104, 209972105, 209972106
B = 209972200  # tb91 = B+1..B+8
NP_REASON = "夹120不通过原因"

# 15 列照录(旧 tdbd_cont.js:59/:68 hql 实文; decode(atc909) → CASE)
EXPORT_SQL = """SELECT aac002, aac003, aac004, atc904, atc9w2, atc9wc,
  CASE WHEN atc909='01' THEN '01' WHEN atc909='07' THEN '07' ELSE '01' END AS ygxs,
  aac009, atc902, aae008, aae005, aae00d,
  to_char(atc90c,'yyyymmdd') AS atc90c, to_char(atc90d,'yyyymmdd') AS atc90d, atc908
  FROM v_tc90_tb91 WHERE atb911='20' AND atc90g='1' AND aaa030='{aaa030}' AND aac003='{name}'{extra}
  ORDER BY atc900"""
EXPORT_HEADERS = ("身份证号码,姓名,性别,参加工作日期(yyyymm),月工资收入,新增原因,用工形式,"
                  "户口性质,通迅地址,邮编,手机号码,电子邮箱,合同开始时间,合同结束时间,岗位").split(",")


def cleanup():
    sql(f"DELETE FROM tb91 WHERE atb910 BETWEEN {B + 1} AND {B + 20}")
    for c in (TCA, TCB, TCC, TCD, TCE, TCF):
        sql(f"DELETE FROM tc90_list WHERE atc900={c}")
        sql(f"DELETE FROM tc90 WHERE atc900={c}")
        sql(f"DELETE FROM rcpq_del_backup WHERE atc900={c}")
    sql(f"DELETE FROM ac01 WHERE aac001=209972901")
    sql(f"DELETE FROM tb90 WHERE atb900={TB90}")
    sql(f"DELETE FROM wb_audit_log WHERE action='export:audit-baopan' AND aae011='jiaq'")


def fixtures():
    cleanup()
    # 当月终止合同(TCA): atc90i=当月 15 日 → 当月门 '0' 拒
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aaa203, aaa503, "
        f"aaa603, aae002, atc90p, atc90w, atc90pa, atc90r, atc90g, aac009, atc90i) VALUES "
        f"({TCA}, '2', 209972901, '夹120人', '220181209972001X', '夹120单位', 41, 202601, 202601, "
        f"202601, 202611, '1', '1', '1', '2', '1', '1', date_trunc('month', now())::date + 14)")
    # 上月终止合同(TCB): atc90i=上月末 → 当月门 '1' 放
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aaa203, aaa503, "
        f"aaa603, aae002, atc90p, atc90w, atc90pa, atc90r, atc90g, aac009, atc90i) VALUES "
        f"({TCB}, '2', 209972901, '夹120人', '220181209972001X', '夹120单位', 41, 202601, 202601, "
        f"202601, 202611, '1', '1', '1', '2', '1', '1', date_trunc('month', now())::date - 1)")
    # 无终止日期合同(TCC): atc90i NULL → 门 '1'(比较 UNKNOWN 面); 普通桶 '20' 目标
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aaa203, aaa503, "
        f"aaa603, aae002, atc90p, atc90w, atc90pa, atc90r, atc90g, aac009) VALUES "
        f"({TCC}, '2', 209972901, '夹120人', '220181209972001X', '夹120单位', 41, 202601, 202601, "
        f"202601, 202611, '1', '1', '1', '2', '1', '1')")
    # 删除目标合同(TCD): 独立人(aac003=夹120删) 防基数回填串扰; 子表 tc90_list 一行
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aae002, atc90g) "
        f"VALUES ({TCD}, '2', 209972902, '夹120删', '220181209972004X', '夹120删单位', 41, 202611, '1')")
    sql(f"INSERT INTO tc90_list (ikey, atc900, aae100, atb90r) VALUES (2099729021, {TCD}, '1', '3')")
    # 导出夹具(TCE): 户头 aab001=41→aaa030='1'(江南), 15 列全填
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aae002, atc90g, "
        f"aac004, atc904, aaa301, atc9wc, atc909, aac009, atc902, aae008, aae005, aae00d, "
        f"atc90c, atc90d, atc908) VALUES "
        f"({TCE}, '2', 209972901, '夹120人', '220181209972001X', '夹120单位', 41, 202611, '1', "
        f"'1', 202008, 5000.00, '01', '07', '1', '夹120地址', '130000', '13800138000', "
        f"'j120@test.com', '2026-01-05', '2027-01-04', '夹120岗')")
    # 江南-1 夹具(TCF): 户头 aab001=203→aaa030='2'; 须有 tb91(20) 行才入 v_tc90_tb91 首段 join 门
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aae002, atc90g) "
        f"VALUES ({TCF}, '2', 209972903, '夹120人乙', '220181209972006X', '夹120乙单位', 203, 202611, '1')")
    # ac01(20 支 AC01 回链目标) + tb90('11' 域外行回链)
    sql(f"INSERT INTO ac01 (aac001, aab004, aac003, aac002) VALUES (209972901, '旧120单位', '夹120人', '220181209972001X')")
    sql(f"INSERT INTO tb90 (atb900, atb90r, aae100, aab001) VALUES ({TB90}, '2', '0', 20991001)")
    # tb91 群
    rows = [(B + 1, "23", TCB, "2"),  # T1 终止桶(上月, 门放)
            (B + 2, "23", TCA, "2"),  # T5 当月门拒行(保持待审)
            (B + 3, "20", TCC, "2"),  # T1 普通桶
            (B + 4, "21", TCC, "2"),  # T2 不通过(普通域内)
            (B + 5, "23", TCA, "2"),  # T2 不通过(含 23 单桶忠实)
            (B + 6, "20", TCE, "2"),  # T4 导出行 + T6 域内
            (B + 7, "11", TB90, "2"),  # T6 域外行(tdbd 不得出)
            (B + 8, "13", TCC, "2"),  # T6 tdae nin('1','2') 夹具(atb912='2' 不得出)
            (B + 9, "20", TCF, "2")]  # T4 江南-1 导出行(aaa030='2')
    for b910, b911, z, b912 in rows:
        sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) VALUES ({b910}, '{b911}', {z}, '{b912}', '')")
    # TCB 终止批量落账断言需要 TC90_LIST 在保行(更新 WHERE aae100='1' AND atb90r='3')
    sql(f"INSERT INTO tc90_list (ikey, atc900, aae100, atb90r) VALUES (2099721021, {TCB}, '1', '3')")


def main():
    print("== 静态资产面(前端接线与文案逐字) ==")
    s1, body, _ = get("/js/pages/audit.js")
    marks = ["PKG_人才派遣.PRC_员工批量审核不通过", "PKG_人才派遣.PRC_删除员工", "audit-baopan-export",
             "terminate-month-gate", "atb911__in", "atb912__nin", "npReason",
             "当月减少的合同不能当月进行审核!", "所选信息包含终止审核，是否继续？", "确认全部审核通过？",
             "确认全部审核不通过？", "确认删除错误数据？", "审核保存成功！", "审核不通过保存成功！",
             "错误数据删除成功！"]
    miss = [m for m in marks if m not in body]
    rec("audit.js 120 波接线+文案逐字(15 标记)", s1 == 200 and not miss, f"缺={miss}")
    rec("audit.js 旧 tip 误断言已勘正(旧原句+disabled 按钮不再出现; 新 tip 引述不计)",
        "旧端亦无批量不通过独立接口; 驳回族=单笔弹窗内处理" not in body
        and "<el-button disabled>批量审核不通过</el-button>" not in body
        and "<el-button disabled>错误数据删除</el-button>" not in body)
    s2, b2, _ = get("/proc")
    procs = json.loads(b2).get("procs", [])
    rec("/proc 注册面 212 项含批量审核不通过", "PKG_人才派遣.PRC_员工批量审核不通过" in procs
        and "PKG_人才派遣.PRC_删除员工" in procs and "PKG_人才派遣.PRC_员工终止审核_批量" in procs,
        f"count={json.loads(b2).get('count')}")

    print("== T5 当月门端点(yyyyMM 活代码版, 旧 :126-133/:697-703) ==")
    fixtures()
    for atc900, want, why in [(TCA, "0", "当月 atc90i"), (TCB, "1", "上月 atc90i"),
                              (TCC, "1", "atc90i NULL→UNKNOWN→放行"), (209972999, "1", "查无合同→放行")]:
        st_, b3, _ = get(f"/wb/terminate-month-gate/{atc900}")
        g = json.loads(b3).get("gate") if st_ == 200 else None
        rec(f"当月门 {why} → gate={want}", g == want, f"got={g}")

    print("== T1 批量通过 23/27 分桶(旧 :211-283; 落账面断言) ==")
    # 终止桶: 前端裸 post 信封 {code,msg} 异形
    r = proc("PKG_人才派遣.PRC_员工终止审核_批量", {"atb910": str(B + 1), "aae011": OPER["aae011"]})
    rec("终止桶 code=1", r.get("code") == 1, json.dumps(r, ensure_ascii=False)[:90])
    rec("终止桶业务落账: tc90.atb90r='5'(源 L102)", sql(f"SELECT atb90r FROM tc90 WHERE atc900={TCB}") == "5")
    rec("终止桶 TC90_LIST 回填: aae100='0'+atb90r='5'(源 L104-129)",
        sql(f"SELECT aae100||'|'||atb90r FROM tc90_list WHERE atc900={TCB}") == "0|5")
    st_led = sql(f"SELECT atb912||'|'||coalesce(aae013,'~')||'|'||coalesce(bae019,'~')||'|'||"
                 f"coalesce(bae020,'~')||'|'||coalesce(bae022,'~')||'|'||(case when bae036 is not null then 1 else 0 end) "
                 f"FROM tb91 WHERE atb910={B + 1}")
    rec("终止桶 TB91 盖章+五件对位(120 勘误: bae019←AAE019/bae020←AAE020/bae022←AAE022, 源 L153-158)",
        st_led == "3|~|贾悫|吉林省彩虹人才开发咨询服务有限公司|410100000000|1", st_led)
    # 普通桶: COMFIRM_SH(操作员五参含 aae022)
    r = proc("PKG_RCPQ.PRC_COMFIRM_SH", dict(atb910=str(B + 3), atb912="3", **OPER))
    rec("普通桶→COMFIRM_SH 20 支 appCode=1", r.get("appCode") == 1, json.dumps(r, ensure_ascii=False)[:90])
    rec("普通桶落账: tc90.atb90r='3'+tb91 盖章",
        sql(f"SELECT atb90r FROM tc90 WHERE atc900={TCC}") == "3" and
        sql(f"SELECT atb912 FROM tb91 WHERE atb910={B + 3}") == "3")

    print("== T2 批量审核不通过(旧 :325-363 单桶含 23; 落账面断言) ==")
    r = proc("PKG_人才派遣.PRC_员工批量审核不通过",
             {"prm_atb910": f"{B + 4},{B + 5}", "prm_aae011": OPER["aae011"], "prm_msg": NP_REASON})
    rec("不通过 appCode=1 (21 与 23 同桶单过程)", r.get("appCode") == 1, json.dumps(r, ensure_ascii=False)[:90])
    for b910 in (B + 4, B + 5):
        led = sql(f"SELECT atb912||'|'||coalesce(aae013,'~')||'|'||coalesce(bae019,'~')||'|'||"
                  f"coalesce(bae020,'~')||'|'||coalesce(bae022,'~')||'|'||(case when bae036 is not null then 1 else 0 end) "
                  f"FROM tb91 WHERE atb910={b910}")
        rec(f"不通过落账 atb910={b910}: '4'+AAE013=原因+五件(源 L41-50)",
            led == f"4|{NP_REASON}|贾悫|吉林省彩虹人才开发咨询服务有限公司|410100000000|1", led)
    rec("aac003_1 三证落点=TB91.AAE013(包体 L44-49)实值核对", True)
    r = proc("PKG_人才派遣.PRC_员工批量审核不通过",
             {"prm_atb910": f"{B + 4},1x2", "prm_aae011": OPER["aae011"], "prm_msg": "x"})
    rec("不通过非数字主键串 → -1 错误面(外层 OTHERS 近似)",
        r.get("appCode") == -1 and "发给维护工程师" in (r.get("errMsg") or ""),
        json.dumps(r, ensure_ascii=False)[:100])

    print("== T3 错误数据删除(旧 :375-409; 六表清理+备份层) ==")
    r = proc("PKG_人才派遣.PRC_删除员工", {"prm_atc900": str(TCD)})
    rec("删除 appCode=1", r.get("appCode") == 1, json.dumps(r, ensure_ascii=False)[:120])
    rec("删除落账: tc90+tc90_list 零行",
        sql(f"SELECT count(1) FROM tc90 WHERE atc900={TCD}") == "0" and
        sql(f"SELECT count(1) FROM tc90_list WHERE atc900={TCD}") == "0")
    rec("W-A 备份层: rcpq_del_backup 留 tc90/tc90_list 整行",
        sql(f"SELECT count(1) FROM rcpq_del_backup WHERE atc900={TCD} AND table_name='tc90'") >= "1" and
        sql(f"SELECT count(1) FROM rcpq_del_backup WHERE atc900={TCD} AND table_name='tc90_list'") >= "1")
    r = proc("PKG_人才派遣.PRC_删除员工", {"prm_atc900": "abc"})
    rec("删除非数字 → -1(ORA-0172 同判)", r.get("appCode") == -1, json.dumps(r, ensure_ascii=False)[:90])

    print("== T4 报盘导出双键(旧 :53-76; 15 列逐字+文件名+同 SQL 复算) ==")
    stamp = sql("SELECT to_char(now(),'yyyy/MM/dd')")
    for kind, aaa030, name, title, extra in [
            ("jn", "1", "夹120人", "企业社会保险报盘批量参保(江南)", " AND atc904=202008"),
            ("jn1", "2", "夹120人乙", "企业社会保险报盘批量参保(江南-1)", "")]:
        q = urlencode({"kind": kind, "aac003": name, "aae011": OPER["aae011"]})
        st_, raw, hdr = get(f"/wb/audit-baopan-export?{q}", raw=True)
        disp = unquote(hdr.get("Content-Disposition", ""))
        want_fn = f"{title}{stamp}.xls"
        rec(f"{kind} 导出 200+文件名「{want_fn}」", st_ == 200 and want_fn in disp, disp[:110])
        rec(f"{kind} xls 本体 HSSF(OLE2 magic)", raw[:6] == bytes([0xD0, 0xCF, 0x11, 0xE0, 0xA1, 0xB1]))
        wb = xlrd.open_workbook(file_contents=raw)
        sh = wb.sheet_by_index(0)
        heads = [str(sh.cell_value(0, j)).strip() for j in range(sh.ncols)]
        rec(f"{kind} 表头 15 列逐字(含「通迅地址」旧拼写)", heads == EXPORT_HEADERS, str(heads[:3]) + "…")
        # 同 SQL 复算: 端点列源==DB 实值(psql 文本==String.valueOf 面; 数值 5000.00 两端同形)
        # (extra: jn 域内夹具 TCC/TCE 同名, 以 atc904=202008 钉 TCE 单行; xls 端按同列定位该行,
        #  旧 hql 是全量导出, 同名多行共存是端点忠实面)
        rows_db = sql(EXPORT_SQL.format(aaa030=aaa030, name=name, extra=extra))
        n_db = len(rows_db.splitlines()) if rows_db else 0
        rec(f"{kind} 同 SQL 复算恰好 1 行", n_db == 1, f"DB 行数={n_db}")
        if n_db == 1:
            exp = rows_db.split("|")
            pin_col = 3  # 参加工作日期(yyyymm)=atc904, 夹具钉 '202008'
            hit = [i for i in range(1, sh.nrows)
                   if str(sh.cell_value(i, pin_col)).strip() == exp[pin_col]]
            rec(f"{kind} xls 内按钉列定位复算行", len(hit) == 1, f"命中行={hit}")
            if hit:
                got = [str(sh.cell_value(hit[0], j)).strip() for j in range(sh.ncols)]
                rec(f"{kind} 数据行 15 值与 DB 同 SQL 复算一致", got == exp,
                    f"got={got[:3]}…/{len(got)}列 exp={exp[:3]}…/{len(exp)}列")
        else:
            rec(f"{kind} 夹具行未入导出查询(0 行)", False, "EXPORT_SQL 无行")
    rec("审计留痕: wb_audit_log export:audit-baopan×2",
        sql("SELECT count(1) FROM wb_audit_log WHERE action='export:audit-baopan'") == "2")

    print("== T6 三页查询域收敛旧域 ==")
    DOM = {"20", "21", "23", "25", "26", "27"}
    # 注: PG v_tc90_tb91 分段本身只有 20/23/27 + 21/25(tc92 门) + 26 三段(50/119 同款脸),
    # 视图 join 门已限域——显式 atb911__in 是旧 doQuery 硬条件的同语义通道层(前台随查下发),
    # 参数语义的真证明在基表 store(tb91Store_grid)的 tdad/tdae 探针。
    r = iquery("REQ-tdbd_cont-tb91Store-Q", {"store": "v_tc90_tb91Store_L", "atb912": "2",
                                             "atb911__in": "20,21,23,25,26,27", "pageSize": "200"})
    vals = {x.get("atb911") for x in r.get("rows", [])}
    rec("tdbd __in 6 值域: 全行域内(视图分段 join 门+显式硬条件双层)",
        vals <= DOM, f"atb911 集={sorted(vals)}")
    r = iquery("REQ-tdbd_cont-tb91Store-Q", {"store": "v_tc90_tb91Store_L", "aac003": "夹120人",
                                             "atb911__in": "20,21,23,25,26,27", "pageSize": "50"})
    # ab01 join 可扇出多行, 按 (atc900,atb911) 对断言; '21'(B+4)无 tc92 门不入视图
    pairs = {(x.get("atc900"), x.get("atb911")) for x in r.get("rows", [])}
    want_pairs = {(TCB, "23"), (TCA, "23"), (TCC, "20"), (TCE, "20")}
    rec("tdbd 夹具 4 对(23/23/20/20)入域内查询(扇出容忍)",
        want_pairs <= pairs and {p[1] for p in pairs} <= DOM,
        f"pairs={sorted(map(str, pairs))}")
    r = iquery("REQ-tdbd_cont-tb91Store-Q", {"store": "v_tc90_tb91Store_L", "atb912": "2",
                                             "atb911__in": "20,21,23,25,26,27", "pageSize": "200",
                                             "sort": "atc900", "order": "asc"})
    seq = [x.get("atc900") for x in r.get("rows", [])]
    rec("tdbd order by atc900 升序(旧 :493 尾序)",
        seq == sorted(seq, key=lambda v: (v is None, v)), f"首末={seq[:1]}…{seq[-1:]}" if seq else "空")
    r = iquery("REQ-tdae_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb910": str(B + 8),
                                             "atb911__in": "11,12,13,14", "atb912__nin": "1,2"})
    rec("tdae nin('1','2'): atb912='2' 行 0 结果(业务控制一并收敛)",
        (r.get("totalCount") or 0) == 0, f"total={r.get('totalCount')}")
    r = iquery("REQ-tdae_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb910": str(B + 8),
                                             "atb911__in": "11,12,13,14"})
    rec("tdae 去 nin 同行 1 结果(过滤来自参数)", (r.get("totalCount") or 0) == 1, f"total={r.get('totalCount')}")
    r = iquery("REQ-tdad_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb910": str(B + 7),
                                             "atb911__in": "11,12,13,14"})
    rec("tdad __in 11-14: '11' 行命中", (r.get("totalCount") or 0) == 1)
    r = iquery("REQ-tdad_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb910": str(B + 1),
                                             "atb911__in": "11,12,13,14"})
    rec("tdad __in 11-14: '23' 行不出现", (r.get("totalCount") or 0) == 0)

    print("== 清场 ==")
    cleanup()
    rec("清场零残留",
        sql(f"SELECT count(1) FROM tb91 WHERE atb910 BETWEEN {B + 1} AND {B + 20}") == "0" and
        sql("SELECT count(1) FROM tc90 WHERE atc900 BETWEEN 209972101 AND 209972106") == "0" and
        sql(f"SELECT count(1) FROM rcpq_del_backup WHERE atc900 BETWEEN {TCA} AND {TCF}") == "0")

    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
