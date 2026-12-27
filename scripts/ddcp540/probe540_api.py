#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单540 T1 tdck 2b 六票读腿 API 探针(本地端·两跑形)。
六键服务端断言: #8 bp-sheng-export / #9 bp-shi-export / #13 bp01-export(省覆写三元+市4列)
/ #11 knbj(开窗即查+DESC+过滤腿) / #12 /hz/bp fc+ace10a=1 / #10 report-pilot static
68bcefbd(RS/HJ 聚合+署名+落款)。夹具=987654 显式段自插自清残0(12-23 常设授权形)。
属地段: 省级='229999000000'(substr(3,2)='99' 中省级滤)·市级='220100000000'(substr='01'·
r2 教训: '229911000000' 第3-4位也是'99' 照中省级滤=夹具段设计必须按滤式倒推)。
用法: python3 probe540_api.py <BASE>   # BASE=http://127.0.0.1:18080
"""
import json, re, subprocess, sys, urllib.request, urllib.parse
import os

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:18080"
PGMODE = sys.argv[3] if len(sys.argv) > 3 else "local"  # local|ssh70(ui520/538 同形: .70 腿库证=ssh 通道 psql, 库证引锚注端恒行)
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-Atc"]
ENV = dict(os.environ, PGPASSWORD="rcpq_dev")
A030 = 987654              # 夹具专属户头(tc9u_bp01.aaa030=numeric(6,0)·现网 1/2·6位显式段)
YM = 202512                # 夹具专属年月
SHENG = "229999000000"     # 省级域 substr(3,2)='99'
SHI = "220100000000"       # 市级域 substr(3,2)='01'
BJS_ID = "68bcefbd-cd26-4e71-ae65-095904877ed1"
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
    with urllib.request.urlopen(BASE + path, timeout=30) as resp:
        return resp.status, dict(resp.headers), resp.read()

def install():
    for t in ("tc9u_bp01", "tc9u_bp02", "tc08", "tc0a", "aa03"):
        sql("DELETE FROM %s WHERE aaa030=%d" % (t, A030))
    # #8 省级域 2 行(abp007 150.00/80.50 → HJ=230.5·normVal stripTrailingZeros)
    sql("""INSERT INTO tc9u_bp01(atc9u0,aae002,aaa030,aaa100,aaa004,aac003,aac002,abp002,
        abp003,abp004,abp005,abp006,abp007,abp00b,abp00c) VALUES
        (9876545401,%d,%d,'%s','T540A01','张五五零','220105199001010011','1','202511','202512',
         '100.00','50.00','150.00','正常','202510'),
        (9876545402,%d,%d,'%s','T540A02','李五五零','220105199001010012','1','202511','202512',
         '60.00','20.50','80.50','正常','202510')""" % (YM, A030, SHENG, YM, A030, SHENG))
    # #9 市级域 2 行(abp007 200.00/300.25)
    sql("""INSERT INTO tc9u_bp01(atc9u0,aae002,aaa030,aaa100,aaa004,aac003,aac002,abp003,
        abp004,abp007) VALUES
        (9876545403,%d,%d,'%s','T540B01','王五五零','220105199001010013','202511','202512','200.00'),
        (9876545404,%d,%d,'%s','T540B02','赵五五零','220105199001010014','202511','202512','300.25')"""
        % (YM, A030, SHI, YM, A030, SHI))
    # #12 fc 启封行 1 行(ace10a='1')
    sql("""INSERT INTO tc9u_bp02(atc9u0,aae002,aaa030,aaa100,aaa001,aac003,aac002,abp002,
        abp003,abp004,abp005,aae019,aae020,aae036,ace10a,ace10b) VALUES
        (9876545405,%d,%d,'%s','T540Q01','张五五零','220105199001010011','正常启封','6800',
         '0.12','0.08','T540OP','朝阳分中心','2025-12-01 10:00:00','1','启封')""" % (YM, A030, SHI))
    # #11 tc08 跨年补缴 2 行(atc900 DESC→首行=5402 李·atc080 NOT NULL)
    sql("""INSERT INTO tc08(atc080,atc900,aae002,aaa030,aaa020,aaa000,aac003,aac002,aae000,
        ksny,jsny,aaa300,atb931,aaa031,aaa021) VALUES
        (9876545403,9876545401,%d,%d,'%s','3','张五五零','220105199001010011',2024,202401,202412,
         300.5,'T540结算单元','T540测试户头','朝阳区分区'),
        (9876545404,9876545402,%d,%d,'%s','3','李五五零','220105199001010012',2024,202401,202412,
         420,'T540结算单元','T540测试户头','朝阳区分区')""" % (YM, A030, SHI, YM, A030, SHI))
    # #13 tc0a 2 行: 市级支 1 行+省级支 1 行(覆写三元可见化·生产省级域零行=数据域实况)
    sql("""INSERT INTO tc0a(atc0a0,atc900,aae002,aaa030,aaa020,aaa001,aac003,aac002,aaa303,
        aaa303_1,atb90s_dw,atb90s_gr,abp00c,abp00d,abp00e,atc90w,aae114,atb930) VALUES
        (9876545401,9876545401,%d,%d,'%s','T540P001','张五五零','220105199001010011',500.00,250.50,
         100,60,'202512','1','2','0','1',987654),
        (9876545402,9876545402,%d,%d,'%s','T540P002','李五五零','220105199001010012',600.00,180.50,
         110,70,'202511','2','1','0','1',987654)""" % (YM, A030, SHI, YM, A030, "229900000000"))
    # #10 署名 ds2
    sql("INSERT INTO aa03(aaa030,aaa031) VALUES (%d,'T540测试户头')" % A030)

def cleanup():
    for t in ("tc9u_bp01", "tc9u_bp02", "tc08", "tc0a", "aa03"):
        sql("DELETE FROM %s WHERE aaa030=%d" % (t, A030))
    leftovers = 0
    for t in ("tc9u_bp01", "tc9u_bp02", "tc08", "tc0a", "aa03"):
        leftovers += int(sql("SELECT count(*) FROM %s WHERE aaa030=%d" % (t, A030)))
    return leftovers

def xls(body):
    import xlrd
    return xlrd.open_workbook(file_contents=body)

def main():
    try:
        install()  # try 内=install 半途炸时 finally 清场仍达(487 课同族: 清场旁路自纠)

        st, hd, body = http("/wb/hz/bp-sheng-export?ym=%d&aaa030=%d&aae011=T540" % (YM, A030))
        cd = hd.get("Content-Disposition", "")
        check("A1 #8 http200+文件名", st == 200 and "省公积补缴记录.xls" in urllib.parse.unquote(cd), cd)
        check("A2 #8 xls魔数", body[:4] == b"\xd0\xcf\x11\xe0", body[:8])
        wb = xls(body)
        check("A2b 产物sheet名=模板实名Sheet1", wb.sheet_names()[0] == "Sheet1", wb.sheet_names())
        sh = wb.sheet_by_name("Sheet1")
        titles = ["序号","个人账号","姓名","证件类型","证件号码","补缴原因","补缴开始月份",
                  "补缴结束月份","单位补缴金额","个人补缴金额","补缴合计金额","公积金补贴",
                  "住房补贴","备注","账户状态","个人末次汇缴月"]
        got = [sh.cell_value(0, j) for j in range(16)]
        check("A3 #8 标题16列verbatim", got == titles, got)
        check("A4 #8 省级恰滤中2行(2201段不被误滤)",
              sh.nrows == 3 and sh.cell_value(1, 2) == "张五五零" and sh.cell_value(2, 1) == "T540A02"
              and str(sh.cell_value(1, 10)) == "150.00", "nrows=%d v=%r" % (sh.nrows, sh.cell_value(1, 10)))
        check("A5 #8 序号ROW_NUMBER(串形=旧String.valueOf同形)", str(sh.cell_value(1, 0)) == "1" and str(sh.cell_value(2, 0)) == "2")

        st, hd, body = http("/wb/hz/bp-shi-export?ym=%d&aaa030=%d&aaa100=%s&aae011=T540"
                            % (YM, A030, urllib.parse.quote(SHI)))
        check("B1 #9 http200+文件名", st == 200 and "市公积补缴记录.xls" in urllib.parse.unquote(hd.get("Content-Disposition", "")))
        sh = xls(body).sheet_by_name("Sheet1")
        check("B2 #9 标题5列+2行",
              [sh.cell_value(0, j) for j in range(5)] == ["个人账号","个人姓名","补缴金额","开始年月","截止年月"]
              and sh.nrows == 3 and str(sh.cell_value(2, 2)) == "300.25",
              "nrows=%d" % sh.nrows)

        st, hd, body = http("/wb/hz/bp01-export?ym=%d&aaa030=%d&aaa020=%s&aae011=T540"
                            % (YM, A030, urllib.parse.quote(SHI)))
        check("C1 #13市级 http200+文件名", st == 200 and "公积金基数申报表.xls" in urllib.parse.unquote(hd.get("Content-Disposition", "")))
        sh = xls(body).sheet_by_name("Sheet1")
        check("C2 #13市级 模板行保留(个人账号*…·无覆写支)",
              sh.cell_value(0, 0) == "个人账号*" and sh.nrows == 2,
              "r0=%r nrows=%d" % (sh.cell_value(0, 0), sh.nrows))
        check("C3 #13市级 数据行1起4列(numeric剥尾零)",
              sh.cell_value(1, 0) == "T540P001" and sh.cell_value(1, 1) == "张五五零"
              and str(sh.cell_value(1, 2)) == "500" and str(sh.cell_value(1, 3)) == "250.5",
              "r1=%r/%r/%s/%s" % (sh.cell_value(1, 0), sh.cell_value(1, 1), sh.cell_value(1, 2), sh.cell_value(1, 3)))

        st, hd, body = http("/wb/hz/bp01-export?ym=%d&aaa030=%d&aaa020=%s&aae011=T540"
                            % (YM, A030, urllib.parse.quote("229900000000")))
        sh = xls(body).sheet_by_name("Sheet1")
        check("D1 #13省级 模板行0-1保留(createRow i+2)",
              sh.nrows == 3 and sh.cell_value(0, 0) == "调整基数模板" and sh.cell_value(1, 0) == "序号",
              "nrows=%d r0=%r" % (sh.nrows, sh.cell_value(0, 0)))
        check("D2 #13省级 覆写三元(j1=526/j2=公司名尾2/j5=01)",
              sh.cell_value(2, 1) == "526"
              and sh.cell_value(2, 2) == "吉林省彩虹人才开发咨询服务有限公司2"
              and sh.cell_value(2, 5) == "01",
              "r2=%r/%r/%r" % (sh.cell_value(2, 1), sh.cell_value(2, 2), sh.cell_value(2, 5)))
        check("D3 #13省级 数据列(c3编号/c7年月01日/c8剥尾零)",
              sh.cell_value(2, 3) == "T540P002" and sh.cell_value(2, 7) == "20251201"
              and str(sh.cell_value(2, 8)) == "180.5",
              "c3=%r c7=%r c8=%s" % (sh.cell_value(2, 3), sh.cell_value(2, 7), sh.cell_value(2, 8)))

        j = json.loads(http("/wb/hz/knbj?ym=%d&aaa030=%d&aaa020=%s" % (YM, A030, urllib.parse.quote(SHI)))[2])
        check("E1 #11 开窗即查2行+DESC首行李",
              isinstance(j, list) and len(j) == 2 and j[0]["aac003"] == "李五五零"
              and j[1]["aae000"] == 2024, "n=%s" % (len(j) if isinstance(j, list) else j))
        j2 = json.loads(http("/wb/hz/knbj?ym=%d&aaa030=%d&aaa020=%s&aac003=%s"
                             % (YM, A030, urllib.parse.quote(SHI), urllib.parse.quote("张五五零")))[2])
        check("E2 #11 姓名过滤腿1行", len(j2) == 1 and j2[0]["aaa300"] == 300.5, "n=%d" % len(j2))
        j3 = json.loads(http("/wb/hz/knbj?ym=%d&aaa030=%d&aaa020=%s" % (YM, A030, urllib.parse.quote("229900000000")))[2])
        check("E3 #11 空域0行", j3 == [], j3)

        j4 = json.loads(http("/wb/hz/bp?ym=%d&kind=housingfund&bucket=fc&ace10a=1&aaa030=%d&aaa020=%s"
                             % (YM, A030, urllib.parse.quote(SHI)))[2])
        check("F1 #12 fc+ace10a=1 恰1行+列集",
              len(j4) == 1 and j4[0]["ace10b"] == "启封" and j4[0]["abp002"] == "正常启封"
              and j4[0]["aaa001"] == "T540Q01" and j4[0].get("aae036"), "n=%d" % len(j4))
        j5 = json.loads(http("/wb/hz/bp?ym=%d&kind=housingfund&bucket=fc&ace10a=2&aaa030=%d&aaa020=%s"
                             % (YM, A030, urllib.parse.quote(SHI)))[2])
        check("F2 #12 ace10a=2 零行(条件滤生效)", j5 == [], j5)

        st, hd, html = http("/wb/report-pilot/static?reportId=%s&aaa030=%d&aaa100=%s&aae002=%d&y=2026&m=12&d=27"
                            % (BJS_ID, A030, urllib.parse.quote(SHENG), YM))
        h = html.decode("utf-8")
        check("G1 #10 http200+标题+抬头", st == 200 and "情况说明" in h and "长春市住房公积金管理中心朝阳分中心：" in h)
        check("G2 #10 正文聚合 RS=2/HJ=230.5", "补2人，共计230.5元" in h,
              re.search(r"补\d+人，共计[\d.]+元", h).group(0) if re.search(r"补\d+人，共计[\d.]+元", h) else "?")
        check("G3 #10 署名+落款", "T540测试户头" in h and "2026年12月27日" in h)

        n = sql("SELECT count(*) FROM wb_audit_log WHERE action LIKE 'export:hz/%' AND target LIKE '%987654%'")
        check("Z1 audit 留痕≥4(export族)", int(n) >= 4, "n=%s" % n)
    finally:
        left = cleanup()
        check("Z2 夹具清场残0", left == 0, "left=%d" % left)
    print("\n== probe540_api: PASS=%d FAIL=%d ==" % (len(PASSED), len(FAILED)))
    sys.exit(1 if FAILED else 0)

main()
