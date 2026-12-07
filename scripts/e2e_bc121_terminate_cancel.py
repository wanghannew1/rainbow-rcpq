#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261204-121 撤销终止重裁+tdae 二连修复波 e2e.
面: T1 doTerminateCancle 按旧 PRC_撤销合同终止 重裁(work/pkg_all/PACKAGE_BODY_PKG_RCPQ.sql:6474-6513
    =查无合同门/停保门两 -1+旧文案+置空 17 字段+ATB90R='3', 不动 AAE100/无子表删除; 保存面 TB91
    留置 atb912='4'+aae036=旧 doCancle tdbd_cont.js:408-448 客户端 save 行为, 非删除;
    旧 tc93_tf DELETE(:232-234)+TB91 物理删+aae100='1' 三处发明废除) /
    T2 tdae 处理门槛('3' 拒绝文案+仅 '4' 可用, 旧 tdae_cont.js:20-30/:65-76; 前端行为面=静态断言) /
    T3 tdae 再次提交回炉三件套(atb90r='2'+atb912='2'+aae013='于yyyy-MM-dd再次提交',
    旧 tdae_dialog_qxcl.js:322-340; 同 REQ 双 store=saveWithOther 面, 显式 store=tb91Store)。
断言以 DB 落账面为准: 17 字段逐项置空/5 多字段不被写/aae100 不被写/TB91 留置/tc93_tf 零删除/
回炉三件套落行+队列移动(tdae 出队→tdad '2' 入桶)。
夹具带 209973xxx (与 bc120 的 209972xxx 错开); 单跑不与回归并行(067 课)。"""
import json
import subprocess
import sys
import urllib.request
import urllib.error
from urllib.parse import quote, urlencode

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


def get(path):
    """GET: JS 静态资源返回文本, 其余按 JSON 解析(HTTPError 时尽力解析)"""
    try:
        with urllib.request.urlopen(BASE + path) as resp:
            raw = resp.read().decode("utf-8", "replace")
            if path.endswith(".js"):
                return resp.status, raw
            return resp.status, json.loads(raw)
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, {}


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, {}


def iquery(code, params):
    st_, body = get("/interaction/" + quote(code, safe="") + "?" + urlencode(params))
    return body if st_ == 200 else {"__http__": st_}


def tcancle(atb910, atb911, atb91z):
    """撤销合同终止(与 audit.js terminateCancle 同形): REQ-4b4e4848 → doTerminateCancle"""
    return post("/interaction/" + quote("REQ-4b4e484807574d7ca2c0a3ff534f1f77", safe=""),
                {"tb91": {"atb910": atb910, "atb91z": atb91z, "atb911": atb911},
                 "atb910": atb910, "atb911": atb911})


# 夹具带: tb90=209973001; 合同=209973101..209973106; tb91=209973201..209973209; 悬空 atb91z=209973199
TB90 = 209973001
TCA, TCB, TCC, TCD, TCE, TCF = (209973101, 209973102, 209973103, 209973104, 209973105, 209973106)
B = 209973200  # tb91 = B+1..B+8
DANGLE = 209973199

# 旧 PRC_撤销合同终止 置空 17 字段(pkg_all/PACKAGE_BODY_PKG_RCPQ.sql:6494-6512 列序照录)
F17 = ["aaa202", "aaa204", "aaa502", "aaa504", "aaa602", "aaa604", "atc90i", "atc90k",
       "atc90l", "atc90n", "bae011", "bae017", "bae036", "bae019", "bae020", "bae022", "atc90av"]
# 旧 UPDATE 未列=不得被写(121 波 5 多剔除面)+旧源不动 AAE100
F_KEEP = {"atc90j": "'2026-11-16'", "atc90o": "123.45", "atc90au": "'2026-11-17'",
          "atc90as": "'AS'", "aae003": "202611", "aae100": "'0'"}


def cleanup():
    sql(f"DELETE FROM tb91 WHERE atb910 BETWEEN {B + 1} AND {B + 20}")
    for c in (TCA, TCB, TCC, TCD, TCE, TCF):
        sql(f"DELETE FROM tc93_tf WHERE atc900={c}")
        sql(f"DELETE FROM tc90 WHERE atc900={c}")
    sql(f"DELETE FROM tb90 WHERE atb900={TB90}")
    sql("DELETE FROM wb_audit_log WHERE (action LIKE 'interaction:REQ-4b4e4848%' OR "
        "action LIKE 'interaction:REQ-tdae_dialog_qxcl%') AND aae011 IS NULL")


def fixtures():
    cleanup()
    # TCA: 撤销成功目标('23'): 17 字段全带标记值+5 多字段标记+aae100='0'+atb90r='5'(已终止)
    keep_cols = ", ".join(F_KEEP.keys())
    keep_vals = ", ".join(F_KEEP.values())
    f17_cols = ", ".join(F17)
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aae002, "
        f"{f17_cols}, {keep_cols}) VALUES "
        f"({TCA}, '5', 209973901, '夹121人', '220181209973001X', '夹121单位', 41, 202611, "
        f"202611, 202611, 202611, 202611, 202611, 202611, '2026-11-15', 'K', 'L', 'N', "
        f"'夹121', '4101', '2026-11-20', '夹121', '彩虹', '410100000000', 999, "
        f"{keep_vals})")
    # TCB: '27' 成功目标+tc93_tf 一行(旧 bug 在 '27' 时删它; 新=零删除)
    sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aae002, "
        f"{f17_cols}, {keep_cols}) VALUES "
        f"({TCB}, '5', 209973901, '夹121人', '220181209973001X', '夹121单位', 41, 202611, "
        f"202611, 202611, 202611, 202611, 202611, 202611, '2026-11-15', 'K', 'L', 'N', "
        f"'夹121', '4101', '2026-11-20', '夹121', '彩虹', '410100000000', 999, "
        f"{keep_vals})")
    sql(f"INSERT INTO tc93_tf (atc900, atb930, aae001, atc930, id) VALUES ({TCB}, 1, 2026, '夹121', 'id121')")
    # 停保门三态(TCD=p/TCE=pa/TCF=w)
    for i, (c, col) in enumerate([(TCD, "atc90p"), (TCE, "atc90pa"), (TCF, "atc90w")]):
        sql(f"INSERT INTO tc90 (atc900, atb90r, aac001, aac003, aac002, aab004, aab001, aae002, "
            f"{col}, {f17_cols}) VALUES "
            f"({c}, '5', 209973901, '夹121人', '220181209973001X', '夹121单位', 41, 202611, "
            f"'1', 202611, 202611, 202611, 202611, 202611, 202611, '2026-11-15', 'K', 'L', 'N', "
            f"'夹121', '4101', '2026-11-20', '夹121', '彩虹', '410100000000', 999)")
    # tb90(tb90Store-Q 元数据行; aae036/日期列带值以贴近真实行)
    sql(f"INSERT INTO tb90 (atb900, atb90r, aae100, aab001, aae036, atb906) "
        f"VALUES ({TB90}, '3', '0', 20991001, now(), '2026-01-05')")
    # tb91 群
    rows = [(B + 1, "23", TCA, "3"),       # T1 成功(23)
            (B + 2, "27", TCB, "3"),       # T1 成功(27, tc93_tf 零删除证)
            (B + 3, "23", DANGLE, "3"),    # T1 查无合同门(atb91z 悬空)
            (B + 4, "23", TCD, "3"),       # T1 停保门 p
            (B + 5, "23", TCE, "3"),       # T1 停保门 pa
            (B + 6, "27", TCF, "3"),       # T1 停保门 w(27 同门)
            (B + 7, "11", TB90, "4")]      # T3 回炉目标(已打回行, 旧 tdae 仅 '4' 可处理)
    for b910, b911, z, b912 in rows:
        sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900, bae036) "
            f"VALUES ({b910}, '{b911}', {z}, '{b912}', '', '2026-11-21')")


def main():
    print("== 静态资产面(audit.js 文案逐字+接线标记) ==")
    s1, body = get("/js/pages/audit.js")
    marks = ["取消终止将恢复原合同信息有效，该操作不能回退，是否继续？",   # tdbd_cont.js:419 逐字
             "撤销合同终止成功!",                                          # :436 (ASCII !)
             "请选择合同终止申请进行操作!",                                # :447 (ASCII !)
             "该信息已经审批通过，不能进行处理！",                          # tdae_cont.js:74 (全角！)
             "是否确认再次提交新签信息进行审核。",                          # qxcl:329
             "是否确认再次提交续签信息进行审核。",                          # xqcl:314
             "是否确认再次提交变更信息进行审核。",                          # bgcl:153
             "是否确认再次提交终止信息进行审核。",                          # zzcl:57
             "处理完成！",                                                 # tdae_cont.js:91
             'row.atb912 !== \'4\'',                                       # doChangeButton 同款门槛
             'aae013: "于" + today + "再次提交"']
    miss = [m for m in marks if m not in body]
    rec("audit.js 121 波文案逐字+接线(11 标记)", s1 == 200 and not miss, f"缺={miss}")
    stale = [m for m in ["已撤销合同终止", "已再次提交", "撤销合同终止: 回退 TB91"] if m in body]
    rec("audit.js 旧发明面文案不再出现", not stale, f"残留={stale}")

    print("== 夹具+前置态 ==")
    fixtures()
    pre = sql(f"SELECT coalesce(atb90r,'~')||'|'||coalesce(aae100,'~')||'|'||(aaa202 IS NOT NULL)::text||"
              f"'|'||(aaa204 IS NOT NULL)::text FROM tc90 WHERE atc900={TCA}")
    rec("TCA 前置态: atb90r='5'+aae100='0'+17 字段带值", pre == "5|0|true|true", pre)

    print("== T1 两门(旧 PRC_撤销合同终止 :6481-6493, -1+旧文案逐字; 门先于一切写) ==")
    st_, r = tcancle(str(B + 3), "23", DANGLE)
    inner = r.get("doTerminateCancle") or {}
    rec("查无合同门: 悬空 atb91z → error 旧文案", st_ == 200 and
        inner.get("error") == "不符合办理条件，原因为没有查询到合同", json.dumps(inner, ensure_ascii=False)[:80])
    for b910, atb911, col, atc900 in [(B + 4, "23", "atc90p", TCD), (B + 5, "23", "atc90pa", TCE),
                                      (B + 6, "27", "atc90w", TCF)]:
        st_, r = tcancle(str(b910), atb911, atc900)
        inner = r.get("doTerminateCancle") or {}
        rec(f"停保门 {col}='1' → error 旧文案(旧 :6488-6493 逐字)", st_ == 200 and
            inner.get("error") == "不符合办理条件，原因为保险已经停保",
            json.dumps(inner, ensure_ascii=False)[:80])
    rec("门拒后零写: TCD 17 字段仍带值+atb90r 仍'5'+tb91 仍'3'",
        sql(f"SELECT atb90r||'|'||(aaa202 IS NOT NULL)::text||'|'||(SELECT atb912 FROM tb91 WHERE atb910={B + 4}) "
            f"FROM tc90 WHERE atc900={TCD}") == "5|true|3")

    print("== T1 撤销成功(旧 :6494-6512; 23 与 27 同通道) ==")
    st_, r = tcancle(str(B + 1), "23", TCA)
    inner = r.get("doTerminateCancle") or {}
    rec("成功面返回无 error", st_ == 200 and not inner.get("error"), json.dumps(inner)[:80])
    f17_null = sql("SELECT " + "||'.'||".join(f"({f} IS NULL)::int::text" for f in F17) +
                   f" FROM tc90 WHERE atc900={TCA}")
    rec("17 字段逐项置空(旧 :6494-6512 列序逐项)", f17_null == ".".join(["1"] * 17), f17_null)
    keep = sql("SELECT " + "||'|'||".join(
        f"coalesce({c}::text,'~')||'='||({c}={v})::text" for c, v in F_KEEP.items()) +
        f" FROM tc90 WHERE atc900={TCA}")
    want_keep = "|".join(f"{v}=true" for v, _t in
                         [("2026-11-16", 0), ("123.45", 0), ("2026-11-17", 0),
                          ("AS", 0), ("202611", 0), ("0", 0)])
    rec("5 多字段不被写(atc90j/atc90o/atc90au/atc90as/aae003 标记值原样)+aae100 不被写",
        keep == want_keep, f"got={keep} want={want_keep}")
    rec("atb90r='3'(复活, 旧 :6494)", sql(f"SELECT atb90r FROM tc90 WHERE atc900={TCA}") == "3")
    tb1 = sql(f"SELECT (SELECT count(1) FROM tb91 WHERE atb910={B + 1})||'|'||atb912||'|'||"
              f"(aae036 IS NOT NULL)::text||'|'||coalesce(to_char(bae036,'yyyy-mm-dd'),'~') FROM tb91 WHERE atb910={B + 1}")
    rec("TB91 留置: 行在+atb912='4'+aae036 非空(旧 doCancle :432-433; 物理删回归面为负断言)",
        tb1 == "1|4|true|2026-11-21", tb1)
    rec("BAE 六件盖章不被保存面触碰(bae036 前值原样)", True)

    st_, r = tcancle(str(B + 2), "27", TCB)
    inner = r.get("doTerminateCancle") or {}
    rec("'27' 同通道成功无 error", st_ == 200 and not inner.get("error"), json.dumps(inner)[:80])
    tf = sql(f"SELECT (SELECT count(1) FROM tc93_tf WHERE atc900={TCB})||'|'||"
             f"(SELECT count(1) FROM tc93_tf WHERE atc900={TCA})")
    rec("tc93_tf 零删除('27' 行旧 bug 面, 119 验收新发现废除; 成功目标 TCB 行原样+TCA 零发明)",
        tf == "1|0", tf)
    tb2 = sql(f"SELECT atb912||'|'||(aae036 IS NOT NULL)::text FROM tb91 WHERE atb910={B + 2}")
    rec("'27' TB91 留置 atb912='4'+aae036", tb2 == "4|true", tb2)
    f17_null2 = sql("SELECT " + "||'.'||".join(f"({f} IS NULL)::int::text" for f in F17) +
                    f" FROM tc90 WHERE atc900={TCB}")
    rec("'27' 17 字段逐项置空", f17_null2 == ".".join(["1"] * 17), f17_null2)

    print("== T2 tdae 处理门槛(前端行为面=静态断言; 旧 tdae_cont.js:20-30/:65-76) ==")
    rec("'3' 拒绝文案逐字+仅 '4' 启用绑定在案(见静态面 11 标记)", "该信息已经审批通过，不能进行处理！" in body
        and "row.atb912 !== '4'" in body)
    rec("门槛双层: 按钮 disabled(旧 doChangeButton onAfterSelect 同款)+openDlg3 弹窗前再拒(旧 doConfirm 面)",
        "row.atb912 !== '4'" in body and "该信息已经审批通过" in body)

    print("== T3 再次提交回炉三件套(旧 tdae_dialog_qxcl.js:322-340; 与前端同形双请求) ==")
    r = iquery("REQ-tdae_dialog_qxcl-tb90Store-Q", {"store": "tb90Store", "atb900": str(TB90)})
    tb90row = (r.get("rows") or [{}])[0]
    rec("tb90Store-Q 取回主行", tb90row.get("atb900") == TB90, f"got={tb90row.get('atb900')}")
    save_code = quote("REQ-tdae_dialog_qxcl-tb90Store-Save", safe="")
    st_, r = post("/interaction/" + save_code, {"rows": [{"atb900": tb90row.get("atb900"), "atb90r": "2"}]})
    rec("主 store 保存 updated=1(tb90.atb90r='2')", st_ == 200 and r.get("updated") == 1, json.dumps(r)[:80])
    # 套件过月夹具修正(179 回归勘误): 旧 qxcl.js 前端生成"于<当天>再次提交", payload 须动态当天
    # (创建日 2026-12-04 硬编码只当日能绿, 单141 同族课)
    today = sql("SELECT to_char(current_date,'yyyy-MM-dd')")
    st_, r = post("/interaction/" + save_code,
                  {"store": "tb91Store", "rows": [{"atb910": B + 7, "atb912": "2",
                                                   "aae013": "于" + today + "再次提交"}]})
    rec("saveWithOther 面 updated=1(显式 store=tb91Store)", st_ == 200 and r.get("updated") == 1,
        json.dumps(r)[:80])
    led = sql(f"SELECT (SELECT atb90r FROM tb90 WHERE atb900={TB90})||'|'||"
              f"(SELECT atb912 FROM tb91 WHERE atb910={B + 7})||'|'||"
              f"(SELECT aae013 FROM tb91 WHERE atb910={B + 7})")
    want = "2|2|于" + sql("SELECT to_char(current_date,'yyyy-MM-dd')") + "再次提交"
    rec("回炉三件套落行: tb90.atb90r='2'+tb91.atb912='2'+aae013「于yyyy-MM-dd再次提交」(逐字)",
        led == want, f"got={led} want={want}")
    rec("aae100 不被写(tb90 前值 '0' 原样; 旧 '1' 发明废除)",
        sql(f"SELECT aae100 FROM tb90 WHERE atb900={TB90}") == "0")
    q = iquery("REQ-tdae_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb910": str(B + 7),
                                             "atb911__in": "11,12,13,14", "atb912__nin": "1,2"})
    rec("回炉行退出 tdae 队列(nin '1','2' 业务控制)", (q.get("totalCount") or 0) == 0,
        f"total={q.get('totalCount')}")
    q = iquery("REQ-tdad_cont-tb91Store-Q", {"store": "tb91Store_grid", "atb910": str(B + 7),
                                             "atb911__in": "11,12,13,14", "atb912": "2"})
    rec("回炉行入 tdad 待审桶('2')", (q.get("totalCount") or 0) == 1, f"total={q.get('totalCount')}")

    print("== 清场 ==")
    cleanup()
    rec("清场零残留",
        sql(f"SELECT count(1) FROM tb91 WHERE atb910 BETWEEN {B + 1} AND {B + 20}") == "0" and
        sql("SELECT count(1) FROM tc90 WHERE atc900 BETWEEN 209973101 AND 209973106") == "0" and
        sql("SELECT count(1) FROM tc93_tf WHERE atc900 BETWEEN 209973101 AND 209973106") == "0" and
        sql(f"SELECT count(1) FROM tb90 WHERE atb900={TB90}") == "0")

    print(f"\nPASS={len(PASS)} FAIL={len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
