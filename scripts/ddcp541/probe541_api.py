#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单541 T2 social 八票 API 探针(两跑形·本地|ssh70)。
六票转款汇总表(#27-#32 真域键读腿·标题 ds3 正则三证互洽)+
#33 /feelist-rows(四模糊域+行键齐+序列对拍)+/feelist-gate+
#34 /feelist-export(POI 读回 40 列对拍+audit 留痕)+前端资产腿。
真域键 202201 实拍(本地 PG·铁律 10): tj0a(1,220100000000,1)/tj0b(1,229900000000,1)/
tj0c(1,220100000000,1)/tj0d(1,229900000000,1)/tj0e(1,220100000000,1)/tj0f(1,220100000000)。
省医保/省公积金=省级区划 229900000000·市医保/市公积金/省工伤/社保=市级 220100000000。
读腿批=零写腿零夹具(feelist-export 的 audit 留痕=铁律 8 报盘导出已覆盖族·常设授权形)。
用法: python3 probe541_api.py <BASE> [local|ssh70]
"""
import json, os, re, subprocess, sys, urllib.request, urllib.parse, io

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:18080"
PGMODE = sys.argv[2] if len(sys.argv) > 2 else "local"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-A", "-t", "-c"]
ENV = dict(os.environ, PGPASSWORD="rcpq_dev")
ID27 = "6a11ded6-4677-44db-a2a7-3921a426352b"
ID28 = "64fbe1a4-6d5b-4fff-a111-a2a9b43f0259"
ID29 = "a96e2fdd-0dd0-4665-a47f-d1f437e8122e"
ID30 = "da5702c7-e4a7-4cdc-8975-bb614ab3febb"
ID31 = "712a72fd-9cde-41ff-9ec9-f6ac60d44e64"
ID32 = "cfc84eb3-5289-4495-a815-13117441ff74"
ID33 = "bdeb761c-8e76-42c0-801f-53fa79b0fcac"
SHI = "220100000000"; SHENG = "229900000000"; YM = "202201"
PASSED, FAILED = [], []

def sql(q):
    if PGMODE == "ssh70":
        import shlex
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
        if r.returncode != 0: raise RuntimeError("ssh70 psql: " + r.stderr[:300])
        return r.stdout.strip()
    r = subprocess.run(PG + [q], capture_output=True, text=True, env=ENV)
    if r.returncode != 0: raise RuntimeError("psql: " + r.stderr[:300])
    return r.stdout.strip()

def check(name, cond, detail=""):
    (PASSED if cond else FAILED).append(name)
    print(("PASS" if cond else "FAIL") + " " + name + ((" | " + str(detail)[:180]) if detail else ""))

def http(path):
    with urllib.request.urlopen(BASE + path, timeout=60) as resp:
        return resp.status, dict(resp.headers), resp.read()

def zkmx(rid, aab020, extra=""):
    q = f"reportId={rid}&aaa030=1&aae002={YM}&aaa020={aab020}" + extra
    st, hd, body = http("/wb/report-pilot/static?" + q)
    return st, body.decode("utf-8", errors="replace")

def main():
    tag = PGMODE  # 库证引锚注端恒行
    # ── A. 六票渲染腿(真域键·读腿) ──
    st, h27 = zkmx(ID27, SHI)
    check("A1 #27社保 200+ds3 substr 拼形(社保YYYY年MM月转款明细)",
        st == 200 and re.search(r'社保\d{4}年\d{2}月转款明细', h27) and len(h27) > 50000,
        f"st={st} len={len(h27)}")
    st, h28 = zkmx(ID28, SHENG, "&atj000=1")
    check("A2 #28省医保 200+族B加一月标题(省医保2022年02月转账明细)",
        st == 200 and re.search(r'省医保\d{4}年\d{2}月转账明细', h28) and "2022年02月" in h28,
        f"st={st} len={len(h28)}")
    st, h29 = zkmx(ID29, SHI, "&atj000=1")
    check("A3 #29市医保 200+ds3(市医保YYYY年MM月医疗保险明细·AAE002+1 quirk)",
        st == 200 and re.search(r'市医保\d{4}年\d{2}月医疗保险明细', h29), f"st={st} len={len(h29)}")
    st, h29b = zkmx(ID29, SHI, "&atj000=2")
    check("A4 #29双条件quirk腿 atj000=2→恒零行(ds1 '1'AND? 忠实·HTML 显著缩)",
        st == 200 and len(h29b) < len(h29) * 0.7, f"st={st} len={len(h29)}->{len(h29b)}")
    st, h30 = zkmx(ID30, SHENG, "&atj000=1")
    check("A5 #30省公积金 200+decode(atj000)标题渲染(转账)+数据带",
        st == 200 and "省公积金" in h30 and "转账" in h30 and len(h30) > 8000, f"st={st} len={len(h30)}")
    st, h31 = zkmx(ID31, SHI, "&atj000=1")
    check("A6 #31市公积金 200+数据带", st == 200 and "市公积金" in h31 and len(h31) > 50000,
        f"st={st} len={len(h31)}")
    st, h32 = zkmx(ID32, SHI)  # 三门无 atj000→NULL 绑→tj0f 270 行照零=空骨架忠实
    check("A7 #32省工伤 200+空骨架(有行月照零·静态带独存)",
        st == 200 and "省工伤" in h32 and len(h32) < 10000, f"st={st} len={len(h32)}")

    # ── B. #33 feelist-rows 腿 ──
    st, hd, body = http("/wb/feelist-rows?aab004=&aac002=&aac003=&atb931=")
    rows = json.loads(body)["rows"]
    check("B1 全量 rows>0 且 cap200+行键齐(atb930/atc931/atc937/aae002)",
        0 < len(rows) <= 200 and all(k in rows[0] for k in
            ("atb930", "atc931", "atc932", "atc937", "aae002", "aac003", "aac002")),
        f"st={st} n={len(rows)}")
    st, hd, body = http("/wb/feelist-rows?aac003=" + urllib.parse.quote("王志强"))
    rows2 = json.loads(body)["rows"]
    check("B2 aac003 精确模糊(王志强全命中)", len(rows2) >= 1 and
        all(r["aac003"] == "王志强" for r in rows2), f"n={len(rows2)}")
    st, hd, body = http("/wb/feelist-rows?aab004=" + urllib.parse.quote("艺术"))
    rows3 = json.loads(body)["rows"]
    check("B3 aab004 模糊 LIKE(艺术→艺术研究院)", len(rows3) >= 1 and
        all("艺术" in (r["atb931"] or "") for r in rows3), f"n={len(rows3)}")
    st, hd, body = http("/wb/feelist-rows?aac003=" + urllib.parse.quote("张三丰541无"))
    check("B4 无命中零行", len(json.loads(body)["rows"]) == 0)
    # 序列对拍: API 返回序 = DB order by atc930 序(同 WHERE 同 LIMIT)
    db_seq = sql("SELECT string_agg(atb930::text||':'||atc931||':'||atc937, ',' ORDER BY atc930) FROM "
        "(SELECT atb930, atc931, atc937, atc930 FROM tc93 WHERE aac003='王志强' ORDER BY atc930 LIMIT 200) t")
    api_seq = ",".join(f"{r['atb930']}:{r['atc931']}:{r['atc937']}" for r in rows2)
    check(f"B5 序列对拍 order atc930({tag}库)", api_seq == db_seq, f"api={api_seq[:60]} db={db_seq[:60]}")

    # ── C. feelist-gate 腿(salary 同门族复用) ──
    g = json.loads(body) if False else None
    st, hd, body = http(f"/wb/feelist-gate?atb930={rows[0]['atb930']}&atc931={rows[0]['atc931']}&atc937={urllib.parse.quote(str(rows[0]['atc937']))}")
    gate = json.loads(body)
    check("C1 feelist-gate notpass_cnt 数值(salary 同门族)", st == 200 and "notpass_cnt" in gate,
        f"st={st} {gate}")

    # ── D. feelist-export 腿 ──
    st, hd, body = http("/wb/feelist-export?aac003=" + urllib.parse.quote("王志强") + "&aae011=PROBE541")
    check("D1 export 200+xlsx 头", st == 200 and body[:2] == b"PK", f"st={st} n={len(body)}")
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(body))
    sh = wb["tc93"]
    expect = ["姓名", "公民身份号码", "员工号", "本次工资总额", "扣款-单位工会经费",
        "当月单位险金合计", "单位代理费", "转款合计", "当月社保缴费基数", "当月医保缴费基数",
        "当月公积金缴费基数", "当月养老单位缴", "当月养老个人缴", "当月失业单位缴", "当月失业个人缴",
        "当月医疗单位缴", "当月医疗个人缴", "当月生育单位缴", "当月工伤单位缴",
        "当月单位公积金月缴存额", "个人公积金月缴存额", "当月公务员医疗补助单位缴",
        "补缴及退款保险差额（单位）", "补缴及退款保险差额（个人）", "大病险（单位承担）",
        "大病险（个人承担）", "扣款-大病险", "扣款-单位工会经费", "扣款-单位代理费",
        "意外险（单位承担）", "返还单位费用", "个人交纳现金", "扣款合计", "累计应税金额",
        "补缴及退款个人所得税", "本次个人所得税(工资部分)", "实发工资", "税后扣除工会会费",
        "税后扣除费用", "本次实发金额(合计)"]
    head = [sh.cell(1, i + 1).value for i in range(40)]
    check("D2 表头 40 列 JSP 序逐列对拍(含 cell28 atc93y1 双头)", head == expect,
        f"首列={head[0]} 尾列={head[-1]} n={len(head)}")
    check("D3 数据行数=同查询行数+首行 aac003 对拍",
        sh.max_row - 1 == len(rows2) and sh.cell(2, 1).value == "王志强",
        f"rows={sh.max_row - 1} vs {len(rows2)}")
    audit = sql("SELECT count(*) FROM wb_audit_log WHERE aae011='PROBE541' AND action='export:feelist'")
    check(f"D4 audit 留痕 export:feelist({tag}库)", int(audit) >= 1, f"n={audit}")

    # ── E. #33 报表通道腿(费用清单弹窗 iframe 同参) ──
    r0 = rows[0]
    q = (f"reportId={ID33}&atb930={r0['atb930']}&atc931={r0['atc931']}&atc937={urllib.parse.quote(str(r0['atc937']))}"
         f"&atc932={r0['atc932']}&aae002={r0['aae002']}&aab004_1=(1,2)")
    st, hd, body = http("/wb/report-pilot/static?" + q)
    check("E1 bdeb761c 费用清单渲染(行值原样+aab004_1 透传)", st == 200 and len(body) > 5000,
        f"st={st} n={len(body)}")

    # ── F. 前端资产腿 ──
    st, hd, jsbody = http("/js/pages/social.js")
    src = open(os.path.join(os.path.dirname(__file__), "../../rcpq-web/src/main/resources/static/js/pages/social.js"), "rb").read() \
        if os.path.exists(os.path.join(os.path.dirname(__file__), "../../rcpq-web/src/main/resources/static/js/pages/social.js")) else None
    import hashlib
    served = hashlib.md5(jsbody).hexdigest()
    localmd5 = hashlib.md5(src).hexdigest() if src else "(local src 不在此端)"
    check(f"F1 social.js 罐内 md5=源同串({tag}端)", st == 200 and (src is None or served == localmd5),
        f"served={served} local={localmd5}")
    check("F2 八键标记齐(zkmxPrint/feeQuery/feeReset/viewFee/feeChannel/feeExport/FL_COLS/ZK)",
        all(m in jsbody.decode("utf-8", errors="replace") for m in
            ("zkmxPrint", "feeQuery", "feeReset", "viewFee", "feeChannel", "feeExport", "FL_COLS", "ZK")))

    print(f"\n== probe541_api {tag} PASS={len(PASSED)} FAIL={len(FAILED)} ==")
    if FAILED: print("FAILED: " + "; ".join(FAILED))
    return 0 if not FAILED else 1

sys.exit(main())
