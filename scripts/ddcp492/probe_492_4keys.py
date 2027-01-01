#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_492_4keys.py — 单492 M22 报表族 4 键 API 级实弹(键① af-jy-export/键② 788f40a5/
键③ ax-xcb-export/键④ 02c4dbaa·492 申报件验收制①②③⑤⑧).

腿面:
  T1 af 导出减员夹具腿(rzjy·aaa030=10210091≠1=bz else 支): xlrd 断言 模板字面量行 verbatim
     (row0 标题/row2 单位编号：107009/row4 单位名称+法人(4,4)+填报日期：2020年12月1日(4,6))
     +row6/row7 列头+数据行 8..10 三行(c1=aaa005/c2=aac003/c3=substr(abp005,3,4)/c4=aac002
     18 位数值形 verbatim/c5=aa10 内联'减员'/c0,c6-c9 空串)+尾部样本残留(row 11..17 □/√·
     模板样本 8..17 十行·N=3<10 残留 7 行如实复刻)+样本止于 17(nrows=18·模板 md5
     abbc685b=live .70 tomcat 部署件双证·xls_templates_extract 24 行形=错误拉取已勘)。
  T2 af 生产腿(chjy·aaa030=1=bz =="1" 支·纯读): 202110 域 285 行→sheet 293 行(8+285)
     +chjy 字面量(单位编号：105185/单位名称：吉林省彩虹…全称)+尾数据行 292 非空
     +样本行全被覆(285>6 残留为零)+c5 值域=aa10 ABP016 内联运行时集全等。
  T3 ax 导出新参保夹具腿: sheet 批量导入 row0[0]=' 职工批量新增报盘'(前导空格 verbatim)
     +row0[3] 规则说明三条+row1 21 列头值 verbatim(col20 单位名称·col21 phantom 空格=
     POI 覆行序列化对齐伪影·夹具在役(N≥1 数据行)时 row0/row1 尾现形 type=0 值''·
     旧 IOUtilTxt 同 POI 同模板同伪影=忠实继承面·xlrd EMPTY 格不可见)+数据行 2..3 两行
     22 格(row2[19]=abp00k 值/row2[20]=aab004/row2[21]=zynum 值·row_len=22 无头尾列=
     裁定⑦)+row3 zynum 空串形+row4 不存在(nrows=4)。
  T4 788f40a5 夹具腿(报表窗·纯读): title colspan=9 rowspan=2+单位编号：105185 字面量 quirk
     (夹具域照显 105185=定义内字面量·Row3 c2 非表达式)+ds4 join 正腿(aa03 夹具行 499901·
     单位名称：彩虹492测试户头 AAA031 拼接真值+填报日期：now 形 TBRQ select 真值臂)
     +数据行 3 行 9 格[RM,AAA005,AAC003,ABP005substr,
     AAC002,ABP016,STR1,STR2,备注'']·seqNum 1..3·停保/□/√ CASE 臂+18 位数值形 aac002
     verbatim 零 .00(fmt 只施数值型修正腿·Layout 要素 6)+隐列 aaa302_1(49211/49213)零现形
     +经办人/图例尾带(单页全量=分页 chrome 不复刻申报)。
  T5 788 生产 CMP(行多重集·Counter): ours 285 数据行(digit-first 计数) vs ora r1+p29+
     p29post 非空行全集覆盖·唯缺页码行('','','N','/','M')=分页 chrome 不复刻申报面;
     白名单排除后零残差。
  T6 02c4dbaa 夹具腿: title $y/$m 参数引用(4992年02月工资表·492 新形制)+数据行 3 行 11 格
     [RM,ABPZZZ,AAC003,ABP001..ABP008] varchar verbatim(.10/.00 尾零照录=normVal 字符串
     不剥·双轨腿)+RM 1..3(裁定⑩ id 序)+NULL 格空(abp005 r2/abp002 r3)+合计带七枚 normVal
     剥尾零(60/15/4/1.8=BigDecimal 臂·TO_CHAR(sum) 同形)于 [4..10]+ABP001 合计缺位 quirk
     (117306.6 零现形·裁⑪)+费率 8%/0.3%/0.02/0.07 字面量+脚注 制表：董健平。
  T7 02c4 生产 CMP: ours 179 数据行(digit-first) vs ora r1+p10 非空行覆盖·白名单页码行
     后零残差。
  T8 400 诚实腿: 788 缺 abp016/02c4 缺 y/unknown reportId 三形 400。
  T9 audit 留痕腿: export:af-jy(≥2)/export:ax-xcb(≥1)/report:pilot-static target 含
   'reportId=788f40a5'(≥2)/'reportId=02c4dbaa'(≥2) wb_audit_log S0 快照后计数——
   reportId 串在 target 列非 detail(detail=JSON extra·local-r2 打错列计 0 课·表结构
   实拍列序 id|aae036|aae011|action|target|detail|app_ip)。
夹具: tc9w1 三行(atc9w0=10210001..3·aae002=499203·aaa030=499901·aaa100='ZZ492ZZZZZZ1'
  ·atc9w1='3'·abp016='1'·baz001=10210011..13·aaa302_1=49211/NULL/49213 隐列探针值·
  aac002=18 位数值形)/tc9w2 两行(10220001..02·499201·499902·'ZZ492ZZZZZZ2'·atc9w1='1'
  ·22 列含 zynum)/tc9w_bp07 三行(id=10230001..03·499202·499903·'ZZ492ZZZZZZ3'·
  abp001-008 尾零探针值)/aa03 一行(499901·aaa031='彩虹492测试户头'·表仅 NOT NULL 列
  aaa030)——主键域 1e7 外互不相交·户头 6 位=aaa030 numeric(6,0) 列宽门
  (local-r1 10210091 族 overflow 课·生产域 max=4)·自插自清(469 形)·生产域零触碰
  (T2/T5/T7 纯读)。
写腿申报(验收制⑧): 键④ PRC_省医保工资表 写腿=门腿拍后取消(不实弹·UI 探针走假户头 -1
  零副作用支+api.proc 捕获形)·本 API 探针键④ 只拍报表窗纯读腿。
用法: python3 -I scripts/ddcp492/probe_492_4keys.py <run-tag>  (.70 腿: REG_BASE=
  http://172.16.0.70:18080 REG_SSH=1 同命令·ora 基准件本地读)"""
import collections
import html as htmlmod
import os
import re
import shlex
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

import xlrd

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
ORA = os.environ.get("ORA492", "work/ddcp492")
RUN = sys.argv[1] if len(sys.argv) > 1 else "r1"
__import__("sys").path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "battery")); import bauth  # 单591: 登录腿补齐(585 改④ urllib 形·battery433 sweep 残余 11 成员收口·凭据 env RCPQ575_PW fail-fast 零落盘·/wb 五族守卫开罐 401 面含 M22 report-pilot 导出)
bauth.burllib(BASE)  # 单591: cookie-jar 默认 opener——后续 urlopen 全带会话

# ── 夹具域(1e7 外三池互不相交) ──
W1_KEYS = (10210001, 10210002, 10210003)          # tc9w1.atc9w0
# 户头 fixture 键=6 位(aaa030 numeric(6,0)·local-r1 10210091 族 numeric field overflow 课)
# ·生产域 max=4(aa03/tc9w1/tc9w2/bp07 实拍)→4999x 远离未来域
AF_YM, AF_HD, AF_DIST = "499203", "499901", "ZZ492ZZZZZZ1"
W2_KEYS = (10220001, 10220002)                    # tc9w2.atc9w0
AX_YM, AX_HD, AX_DIST = "499201", "499902", "ZZ492ZZZZZZ2"
BP_KEYS = (10230001, 10230002, 10230003)          # tc9w_bp07.id
BP_YM, BP_HD, BP_DIST = "499202", "499903", "ZZ492ZZZZZZ3"
W1_IN = ",".join(map(str, W1_KEYS))
W2_IN = ",".join(map(str, W2_KEYS))
BP_IN = ",".join(map(str, BP_KEYS))
A0 = 0  # audit 快照 id(S0 拍)

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


def sql(q):
    if SSH70:
        argv = ["ssh", "-o", "BatchMode=yes", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h 127.0.0.1 -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        argv = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(argv, capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        print("SQL-ERR:", q[:160], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def get(url, timeout=120):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return resp.status, resp.read(), dict(resp.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)


def rows_of(html_text):
    """HTML 表→行文本列表(归一: &nbsp;→空·去标签·unescape·<br/>→\n·剥行尾空白)。"""
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", html_text, re.S):
        cells = []
        for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S):
            t = re.sub(r"<br\s*/?>", "\n", td)
            t = re.sub(r"<[^>]+>", "", t)
            t = htmlmod.unescape(t).replace("\xa0", " ")
            cells.append(t.rstrip())
        out.append(cells)
    return out


def ne_rows(parsed):
    """非空行(tuple 化供 Counter)·剔除 chrome 行(两侧对称·不复刻申报面):
    ①页码行('','N','/','M' 形=分页 chrome)②填报日期行(渲染时 now 形 chrome·ora 抓取件
    12-18 定格 vs 现渲染日历日逐日偏移不可复刻——468批2 电池 run-626 T5.2/5.3/5.4 三 FAIL
    定谳=探针日期脆弱性非应用缺陷(批2 刀零涉: 昨日同罐 12-18 全绿·今日惟日历差·双向实证
    ora 件 grep 12月18日+现渲染 curl 12月19日)·单492 签收后勘微随批候裁 2026-12-19·
    日期行在性仍由 T4.3 regex 断)"""
    out = []
    for r in parsed:
        if not any(c.strip() for c in r):
            continue
        if (len(r) == 8 and r[0] == "" and r[1] == "" and r[3] == "/" and r[5] == ""
                and r[2].isdigit() and r[4].isdigit()):
            continue
        if any(re.match(r"^填报日期：\d{4}年\d{2}月\d{2}日$", c.strip()) for c in r):
            continue
        out.append(tuple(r))
    return out


# ── 夹具值 ──
W1 = [
    # (baz001, aaa005, aac003, abp005, aac002, aaa302_1)
    (10210011, "彩虹甲单位", "甲四九二", "ZZ9201AA", "220100194901014921", 49211),
    (10210012, "彩虹乙单位", "乙四九二", "ZZ9202BB", "220100199202024922", None),
    (10210013, "彩虹丙单位", "丙四九二", "ZZ9203CC", "220100198706084923", 49213),
]
W2 = [
    dict(abp001="492AA", aac002="220100194901014921", aac003="戊四九二", abp005="920001",
         abp006="长春市", abp004="2", abp007="19900101", abp008="20150301", abp009="1",
         abp00a="11", abp00b="10", abp00c="10", abp00d="130102199001014921", abp00e="130000",
         abp00f="0431-8492", abp00g="长春市XYZ路492号", abp00h="130000", abp00i="1",
         abp00j="20200101", abp00k="4920.00", aab004="彩虹492单位", zynum="Z492注1"),
    dict(abp001="492BB", aac002="220100199202024922", aac003="己四九二", abp005="920002",
         abp006="长春市", abp004="1", abp007="19920202", abp008="20200202", abp009="2",
         abp00a="12", abp00b="20", abp00c="20", abp00d="130102199202024922", abp00e="130022",
         abp00f="0431-8493", abp00g="吉林市XYZ路492号", abp00h="130022", abp00i="2",
         abp00j="20210101", abp00k="3920.00", aab004="彩虹492单位", zynum=""),
]
BP = [
    # (abpzzz, aac003, abp001, abp002, abp003, abp004, abp005, abp006, abp007, abp008)
    ("Z1", "丁四九二", "49201.10", "1000.50", "10.00", "5.00", "2.50", "0.30", "1018.30", "48182.80"),
    ("Z2", "庚四九二", "39202.20", "2000.25", "20.00", "6.00", None, "0.60", "2026.85", "37175.35"),
    ("Z3", "辛四九二", "29203.30", None, "30.00", "4.00", "1.50", "0.90", "36.40", "29166.90"),
]
BP_SUMS = ["3000.75", "60", "15", "4", "1.8", "3081.55", "114525.05"]  # abp002..008 剥尾零


def ins_w1():
    for i, k in enumerate(W1_KEYS):
        baz, a5, a3, a5p, a2, a302 = W1[i]
        v302 = str(a302) if a302 is not None else "NULL"
        sql(f"""INSERT INTO tc9w1 (atc9w0, baz001, aae002, aaa030, aaa100, atc9w1, abp016,
              aaa005, aac003, abp005, aac002, aaa302_1)
              VALUES ({k}, {baz}, {AF_YM}, {AF_HD}, '{AF_DIST}', '3', '1',
              '{a5}', '{a3}', '{a5p}', '{a2}', {v302})""")


def ins_w2():
    cols = ["abp001", "aac002", "aac003", "abp005", "abp006", "abp004", "abp007", "abp008",
            "abp009", "abp00a", "abp00b", "abp00c", "abp00d", "abp00e", "abp00f", "abp00g",
            "abp00h", "abp00i", "abp00j", "abp00k", "aab004", "zynum"]
    for i, k in enumerate(W2_KEYS):
        vals = ", ".join(f"'{W2[i][c]}'" for c in cols)
        sql(f"""INSERT INTO tc9w2 (atc9w0, aae002, aaa030, aaa100, atc9w1, {",".join(cols)})
              VALUES ({k}, {AX_YM}, {AX_HD}, '{AX_DIST}', '1', {vals})""")


def ins_bp():
    for i, k in enumerate(BP_KEYS):
        z, a3n, *amts = BP[i]
        cells = ", ".join("NULL" if v is None else f"'{v}'" for v in amts)
        sql(f"""INSERT INTO tc9w_bp07 (id, aae002, aaa030, aaa020, abpzzz, aac003,
              abp001, abp002, abp003, abp004, abp005, abp006, abp007, abp008)
              VALUES ({k}, {BP_YM}, {BP_HD}, '{BP_DIST}', '{z}', '{a3n}', {cells})""")


def cleanup():
    sql(f"DELETE FROM aa03 WHERE aaa030={AF_HD}")   # T4.3 ds4 正腿夹具行
    sql(f"DELETE FROM tc9w_bp07 WHERE id IN ({BP_IN})")
    sql(f"DELETE FROM tc9w2 WHERE atc9w0 IN ({W2_IN})")
    sql(f"DELETE FROM tc9w1 WHERE atc9w0 IN ({W1_IN})")


# ══════════════════════════════ S0 ══════════════════════════════
print(f"== probe_492_4keys {RUN} base={BASE} ssh70={SSH70} ==")
cleanup()   # 残域先清(幂等)
A0 = int(sql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
pre285 = sql("SELECT count(1) FROM tc9w1 WHERE atc9w1='3' AND abp016='1' AND aae002=202110 AND aaa030=1 AND aaa100='220100000000'")
pre179 = sql("SELECT count(1) FROM tc9w_bp07 WHERE aae002=202110 AND aaa030=1 AND aaa020='229900000000'")
rec("S0.1 生产 CMP 域前置(788=285)", pre285 == "285", f"got={pre285}")
rec("S0.2 生产 CMP 域前置(02c4=179)", pre179 == "179", f"got={pre179}")
ins_w1(); ins_w2(); ins_bp()
sql(f"INSERT INTO aa03 (aaa030, aaa031) VALUES ({AF_HD}, '彩虹492测试户头')")   # T4.3 ds4 正腿(仅 NOT NULL 列 aaa030·local-r2 无行→空串臂课)
cnt = sql(f"SELECT count(1) FROM tc9w1 WHERE aae002={AF_YM} AND aaa030={AF_HD}")
rec("S0.3 tc9w1 夹具 3 行", cnt == "3", f"got={cnt}")
cnt = sql(f"SELECT count(1) FROM tc9w2 WHERE aae002={AX_YM} AND aaa030={AX_HD}")
rec("S0.4 tc9w2 夹具 2 行", cnt == "2", f"got={cnt}")
cnt = sql(f"SELECT count(1) FROM tc9w_bp07 WHERE aae002={BP_YM} AND aaa030={BP_HD}")
rec("S0.5 tc9w_bp07 夹具 3 行", cnt == "3", f"got={cnt}")

# ════════════════════════ T1 af 夹具腿(rzjy) ════════════════════════
q = urllib.parse.urlencode({"aae002": AF_YM, "aaa030": AF_HD, "aaa100": AF_DIST,
                            "aae011": "jiaq"})
st, body, hd = get(f"{BASE}/wb/af-jy-export?{q}")
rec("T1.1 af 导出 200+xls", st == 200 and "vnd.ms-excel" in hd.get("Content-Type", ""),
    f"st={st} ct={hd.get('Content-Type')}")
wb = xlrd.open_workbook(file_contents=body)
sh = wb.sheet_by_name("Sheet1")
rec("T1.2 模板字面量 row0/row2/row4 verbatim(rzjy)",
    sh.cell_value(0, 0) == "职工基本医疗保险参保登记表"
    and sh.cell_value(2, 0) == "单位编号：107009"
    and sh.cell_value(4, 0) == "单位名称：吉林省人力资源服务有限责任公司"
    and sh.cell_value(4, 4) == "法人签字或盖章："
    and sh.cell_value(4, 6) == "填报日期：2020年12月1日",
    f"r0={sh.cell_value(0,0)!r} r2={sh.cell_value(2,0)!r} r4={sh.cell_value(4,0)!r}")
hdr = [sh.cell_value(6, c) for c in range(10)]
rec("T1.3 列头 row6/row7 verbatim",
    hdr[0] == "序 号" and hdr[1] == "个人编号" and hdr[2] == "姓 名" and hdr[3] == "性 别"
    and hdr[4] == "身 份 证 号" and hdr[5] == "变更类型" and hdr[6] == "缴费基数"
    and hdr[7] == "变动情况" and hdr[9] == "备 注"
    and sh.cell_value(7, 6) == "或养老金" and sh.cell_value(7, 7) == "增" and sh.cell_value(7, 8) == "减",
    f"hdr={hdr}")
d = [[sh.cell_value(8 + i, c) for c in range(10)] for i in range(3)]
rec("T1.4 数据行 8..10 三行(c1=aaa005/c3=substr 9201../c4=18 位 verbatim/c5=aa10 '减员')",
    d[0] == ["", "彩虹甲单位", "甲四九二", "9201", "220100194901014921", "减员", "", "", "", ""]
    and d[1] == ["", "彩虹乙单位", "乙四九二", "9202", "220100199202024922", "减员", "", "", "", ""]
    and d[2] == ["", "彩虹丙单位", "丙四九二", "9203", "220100198706084923", "减员", "", "", "", ""],
    f"d0={d[0]} d1={d[1]}")
res = [[sh.cell_value(r, c) for c in (7, 8)] for r in range(11, 18)]
rec("T1.5 尾部样本残留 row11..17 □/√(模板样本 8..17 十行·N=3<10 残留 7 行如实)",
    res == [["□", "√"]] * 7, f"res_n={len(res)} r11={res[0] if res else None}")
rec("T1.6 样本止于 17(nrows=18·真模板 abbc685b=.70 在役部署双证)",
    sh.nrows == 18 and sh.cell_value(17, 7) == "□", f"nrows={sh.nrows} r17[7]={sh.cell_value(17,7)!r}")

# ════════════════════════ T2 af 生产腿(chjy·纯读) ════════════════════════
q = urllib.parse.urlencode({"aae002": "202110", "aaa030": "1",
                            "aaa100": "220100000000", "aae011": "jiaq"})
st, body, hd = get(f"{BASE}/wb/af-jy-export?{q}")
rec("T2.1 生产导出 200", st == 200, f"st={st}")
wb = xlrd.open_workbook(file_contents=body)
sh = wb.sheet_by_name("Sheet1")
rec("T2.2 chjy 字面量(单位编号：105185/彩虹全称)",
    sh.cell_value(2, 0) == "单位编号：105185"
    and sh.cell_value(4, 0) == "单位名称：吉林省彩虹人才开发咨询服务有限公司",
    f"r2={sh.cell_value(2,0)!r} r4={sh.cell_value(4,0)!r}")
rec("T2.3 285 数据行→sheet 293 行(样本行全覆·残留为零)",
    sh.nrows == 293 and sh.cell_value(291, 7) == "" and sh.cell_value(292, 4) != "",
    f"nrows={sh.nrows} r291[7]={sh.cell_value(291,7)!r}")
c5s = {sh.cell_value(8 + i, 5) for i in range(285)}
exp_c5s = set(sql("SELECT DISTINCT coalesce((SELECT aaa103 FROM aa10 WHERE aaa100='ABP016' "
                  "AND aaa102=t.abp016),'') FROM tc9w1 t WHERE t.atc9w1='3' AND t.aae002=202110 "
                  "AND t.aaa030=1 AND t.aaa100='220100000000'").splitlines())
rec("T2.4 c5 值域=aa10 ABP016 内联运行时集全等", c5s == exp_c5s,
    f"c5s={c5s} exp={exp_c5s}")

# ════════════════════════ T3 ax 夹具腿 ════════════════════════
q = urllib.parse.urlencode({"aae002": AX_YM, "aaa030": AX_HD, "aaa100": AX_DIST,
                            "aae011": "jiaq"})
st, body, hd = get(f"{BASE}/wb/ax-xcb-export?{q}")
rec("T3.1 ax 导出 200+xls", st == 200 and "vnd.ms-excel" in hd.get("Content-Type", ""),
    f"st={st} ct={hd.get('Content-Type')}")
wb = xlrd.open_workbook(file_contents=body)
sh = wb.sheet_by_name("批量导入")
rec("T3.2 行 0-1 保留零改写(标题前导空格 verbatim+规则说明+21 列头值·col21 phantom 空格=POI 覆行伪影)",
    sh.cell_value(0, 0) == " 职工批量新增报盘" and "报盘填写规则说明" in str(sh.cell_value(0, 3))
    and sh.cell_value(1, 0) == "证件类型*" and sh.cell_value(1, 20) == "单位名称"
    and sh.row_len(1) in (21, 22)
    and (sh.row_len(1) == 21 or sh.cell_type(1, 21) in (0, 6)),
    f"r0[0]={sh.cell_value(0,0)!r} r1ncols={sh.row_len(1)} "
    f"r1c21type={sh.cell_type(1, 21) if sh.row_len(1) > 21 else '-'}")
d0 = [sh.cell_value(2, c) for c in range(22)]
rec("T3.3 数据行 2 两行(22 格·c19=abp00k/c20=aab004/c21=zynum 无头尾列)",
    d0[0] == "492AA" and d0[1] == "220100194901014921" and d0[2] == "戊四九二"
    and d0[19] == "4920.00" and d0[20] == "彩虹492单位" and d0[21] == "Z492注1"
    and sh.row_len(2) == 22,
    f"d0[0,1,2,19,20,21]={d0[0]},{d0[1]},{d0[2]},{d0[19]},{d0[20]},{d0[21]}")
d1 = [sh.cell_value(3, c) for c in range(22)]
rec("T3.4 数据行 3(空串 zynum 形)", d1[2] == "己四九二" and d1[21] == "" and sh.row_len(3) == 22,
    f"d1[2]={d1[2]!r} d1[21]={d1[21]!r} ncols={sh.row_len(3)}")
rec("T3.5 row4 不存在(数据止·行 0-1 外全自建)", sh.nrows == 4, f"nrows={sh.nrows}")

# ════════════════════════ T4 788 夹具腿 ════════════════════════
q = urllib.parse.urlencode({"reportId": "788f40a5-a063-4085-9802-5dd1e8eba01f",
                            "aaa030": AF_HD, "aae002": AF_YM, "aaa100": AF_DIST,
                            "abp016": "1", "atc9w1": "3"})
st, body, hd = get(f"{BASE}/wb/report-pilot/static?{q}")
n788 = body.decode("utf-8")
rec("T4.1 报表窗 200+标题 colspan=9 rowspan=2(隐列收缩)",
    st == 200 and re.search(r"<td class='u_r01' colspan=9 rowspan=2>基本医疗保险参保登记表</td>", n788) is not None,
    f"st={st}")
rec("T4.2 定义内字面量 quirk(单位编号：105185 夹具域照显·Row3 c2 非表达式)",
    "单位编号：105185" in n788, "")
rec("T4.3 ds4 join 正腿(aa03 夹具行·AAA031 拼接真值+TBRQ 填报日期：now 形 select 真值臂)",
    "单位名称：彩虹492测试户头" in n788
    and re.search(r"填报日期：\d{4}年\d{2}月\d{2}日", n788) is not None,
    "")
drs = [r for r in rows_of(n788) if any("四九二" in c for c in r)]
rec("T4.4 数据行 3 行 9 格(seqNum 1..3·停保/□/√ CASE 臂·substr 9201..)",
    len(drs) == 3
    and drs[0] == ["1", "彩虹甲单位", "甲四九二", "9201", "220100194901014921", "停保", "□", "√", ""]
    and drs[1] == ["2", "彩虹乙单位", "乙四九二", "9202", "220100199202024922", "停保", "□", "√", ""]
    and drs[2] == ["3", "彩虹丙单位", "丙四九二", "9203", "220100198706084923", "停保", "□", "√", ""],
    f"n={len(drs)} d0={drs[0] if drs else None}")
rec("T4.5 fmt 修正腿(18 位数值形 aac002 verbatim 零 .00·Layout 要素 6)",
    "220100194901014921" in n788 and ".00</td>" not in n788, "")
rec("T4.6 隐列 col1/col8 零现形(baz001 10210011/aaa302_1 49211/49213)",
    "10210011" not in n788.replace("单位编号：105185", "") and "49211" not in n788
    and "49213" not in n788, "")
rec("T4.7 尾带(经办人行+图例行·单页全量=分页 chrome 不复刻申报)",
    "单位经办人：（签字或加盖名章）" in n788 and "变更类型：新参保" in n788, "")

# ════════════════════════ T5 788 生产 CMP(行多重集) ════════════════════════
q = urllib.parse.urlencode({"reportId": "788f40a5-a063-4085-9802-5dd1e8eba01f",
                            "aaa030": "1", "aae002": "202110",
                            "aaa100": "220100000000", "abp016": "1", "atc9w1": "3"})
st, body, hd = get(f"{BASE}/wb/report-pilot/static?{q}")
ours = ne_rows(rows_of(body.decode("utf-8")))
p1 = ne_rows(rows_of(open(f"{ORA}/ora_788f40a5_202110_r1.html", encoding="utf-8", errors="replace").read()))
p29 = ne_rows(rows_of(open(f"{ORA}/ora_788f40a5_202110_p29_r1.html", encoding="utf-8", errors="replace").read()))
p29p = ne_rows(rows_of(open(f"{ORA}/ora_788f40a5_202110_p29post_r1.html", encoding="utf-8", errors="replace").read()))
dig = sum(1 for r in ours if r[0].isdigit())
co = collections.Counter(ours)
m1 = collections.Counter(p1) - co
m29 = collections.Counter(p29) - co
mp = collections.Counter(p29p) - co
rec("T5.1 数据行数=285(digit-first)", dig == 285, f"got={dig}")
rec("T5.2 页 1 行多重集覆盖(白名单页码行后零残差)", not m1,
    f"p1rows={len(p1)} miss={dict(m1)}")
rec("T5.3 p29 行多重集覆盖", not m29, f"p29rows={len(p29)} miss={dict(m29)}")
rec("T5.4 p29post 尾带覆盖(经办人/图例)", not mp, f"p29p={len(p29p)} miss={dict(mp)}")

# ════════════════════════ T6 02c4 夹具腿 ════════════════════════
q = urllib.parse.urlencode({"reportId": "02c4dbaa-d772-4c0d-9c31-2f829fdf6902",
                            "aae002": BP_YM, "aaa030": BP_HD, "aaa020": BP_DIST,
                            "y": "4992", "m": "02"})
st, body, hd = get(f"{BASE}/wb/report-pilot/static?{q}")
n02 = body.decode("utf-8")
rec("T6.1 报表窗 200+标题 $y/$m 形制(4992年02月工资表)",
    st == 200 and "吉林省彩虹人才开发咨询服务有限公司派遣员工4992年02月工资表" in n02, f"st={st}")
drs = [r for r in rows_of(n02) if any("四九二" in c for c in r)]
rec("T6.2 数据行 3 行 11 格(RM 1..3 id 序·varchar verbatim 尾零照录·NULL 格空)",
    len(drs) == 3
    and drs[0] == ["1", "Z1", "丁四九二", "49201.10", "1000.50", "10.00", "5.00", "2.50",
                   "0.30", "1018.30", "48182.80"]
    and drs[1] == ["2", "Z2", "庚四九二", "39202.20", "2000.25", "20.00", "6.00", "",
                   "0.60", "2026.85", "37175.35"]
    and drs[2] == ["3", "Z3", "辛四九二", "29203.30", "", "30.00", "4.00", "1.50",
                   "0.90", "36.40", "29166.90"],
    f"n={len(drs)} d0={drs[0] if drs else None} d1={drs[1] if len(drs)>1 else None}")
tr = [r for r in rows_of(n02) if any("3081.55" in c for c in r)]
rec("T6.3 合计带七枚 normVal 剥尾零于[4..10](BigDecimal 臂·60/15/4/1.8 形)",
    len(tr) == 1 and tr[0][4:] == BP_SUMS, f"tr={tr[0] if tr else None}")
rec("T6.4 合计行 c2-c5 无行标 quirk(裁⑪·四格空)",
    len(tr) == 1 and all(c.strip() == "" for c in tr[0][:4]), f"c0..c4={tr[0][:5] if tr else None}")
rec("T6.5 ABP001 合计缺位 quirk(117306.6 零现形·裁⑪)", "117306.6" not in n02, "")
rec("T6.6 费率字面量 8%/0.3%/0.02/0.07+脚注 制表：董健平",
    ">8%</td>" in n02 and ">0.3%</td>" in n02 and ">0.02</td>" in n02 and ">0.07</td>" in n02
    and "制表：董健平" in n02, "")

# ════════════════════════ T7 02c4 生产 CMP ════════════════════════
q = urllib.parse.urlencode({"reportId": "02c4dbaa-d772-4c0d-9c31-2f829fdf6902",
                            "aae002": "202110", "aaa030": "1",
                            "aaa020": "229900000000", "y": "2021", "m": "10"})
st, body, hd = get(f"{BASE}/wb/report-pilot/static?{q}")
ours = ne_rows(rows_of(body.decode("utf-8")))
p1 = ne_rows(rows_of(open(f"{ORA}/ora_02c4dbaa_202110_r1.html", encoding="utf-8", errors="replace").read()))
p10 = ne_rows(rows_of(open(f"{ORA}/ora_02c4dbaa_202110_p10_r1.html", encoding="utf-8", errors="replace").read()))
dig = sum(1 for r in ours if r[0].isdigit())
co = collections.Counter(ours)
m1 = collections.Counter(p1) - co
m10 = collections.Counter(p10) - co
rec("T7.1 数据行数=179(digit-first)", dig == 179, f"got={dig}")
rec("T7.2 页 1 行多重集覆盖(白名单页码行后零残差)", not m1,
    f"p1rows={len(p1)} miss={dict(m1)}")
rec("T7.3 p10 尾带覆盖(合计七枚+制表脚注)", not m10, f"p10rows={len(p10)} miss={dict(m10)}")

# ════════════════════════ T8 400 诚实腿 ════════════════════════
st, body, hd = get(f"{BASE}/wb/report-pilot/static?reportId=788f40a5-a063-4085-9802-5dd1e8eba01f"
                   "&aaa030=1&aae002=202110&aaa100=220100000000&atc9w1=3")
rec("T8.1 788 缺 abp016=400", st == 400, f"st={st} body={body[:80]}")
st, body, hd = get(f"{BASE}/wb/report-pilot/static?reportId=02c4dbaa-d772-4c0d-9c31-2f829fdf6902"
                   "&aae002=202110&aaa030=1&aaa020=229900000000&m=10")
rec("T8.2 02c4 缺 y=400", st == 400, f"st={st}")
st, body, hd = get(f"{BASE}/wb/report-pilot/static?reportId=ffffffff&aaa030=1")
rec("T8.3 unknown reportId=400", st == 400, f"st={st}")

# ════════════════════════ T9 audit 留痕腿 ════════════════════════
n_af = sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='export:af-jy'")
n_ax = sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='export:ax-xcb'")
n_rp = sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='report:pilot-static'"
           f" AND target LIKE '%788f40a5%'")
n_rp2 = sql(f"SELECT count(1) FROM wb_audit_log WHERE id>{A0} AND action='report:pilot-static'"
            f" AND target LIKE '%02c4dbaa%'")
rec("T9 audit 四形留痕(af≥2/ax≥1/report×2)", int(n_af) >= 2 and int(n_ax) >= 1
    and int(n_rp) >= 2 and int(n_rp2) >= 2,
    f"af={n_af} ax={n_ax} rp788={n_rp} rp02c4={n_rp2}")

# ════════════════════════ S9 清场 ════════════════════════
cleanup()
z1 = sql(f"SELECT count(1) FROM tc9w1 WHERE atc9w0 IN ({W1_IN})"
         f" OR (aae002={AF_YM} AND aaa030={AF_HD})")
z2 = sql(f"SELECT count(1) FROM tc9w2 WHERE atc9w0 IN ({W2_IN})"
         f" OR (aae002={AX_YM} AND aaa030={AX_HD})")
z3 = sql(f"SELECT count(1) FROM tc9w_bp07 WHERE id IN ({BP_IN})"
         f" OR (aae002={BP_YM} AND aaa030={BP_HD})")
rec("S9 三域清零", z1 == "0" and z2 == "0" and z3 == "0", f"w1={z1} w2={z2} bp={z3}")
post285 = sql("SELECT count(1) FROM tc9w1 WHERE atc9w1='3' AND abp016='1' AND aae002=202110 AND aaa030=1 AND aaa100='220100000000'")
post179 = sql("SELECT count(1) FROM tc9w_bp07 WHERE aae002=202110 AND aaa030=1 AND aaa020='229900000000'")
rec("S9 生产域原值维持(285/179 纯读不损)", post285 == "285" and post179 == "179",
    f"285→{post285} 179→{post179}")

print(f"\n== {RUN} summary: PASS={len(PASS)} FAIL={len(FAIL)} ==")
if FAIL:
    print("FAILS:", FAIL)
sys.exit(1 if FAIL else 0)
