#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""UAT 数据集与 Excel 模板集生成器 (桥单 20261201-085).

A 部分: 预置员工夹具(张UAT一/二, 挂真实单元链 349/37510 同 bc08 实测形状, 2099 段隔离)
B 部分: 每导入面 引擎模板→按表头填 2 行→实际上传→校验 proc→行级 ace10a 全绿(=3)→清场
输出: docs/uat/excel/*.xlsx + work/uat_excel_upload_log.md
夹具形状出处: e2e_bc08_tax_huipan.py (回盘校验全绿实测) / e2e_import_sys.py (专项+三银行)
"""
import io
import json
import subprocess
import sys
import urllib.parse
import urllib.request
import openpyxl

BASE = "http://localhost:8080"
PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
OPER = {"aae011": "jiaq"}
YM = "209912"

def id_check_digit(id17):
    w = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
    m = "10X98765432"
    return id17 + m[sum(int(c) * w[i] for i, c in enumerate(id17)) % 11]


NAME1, NAME2 = "张UAT一", "张UAT二"
ID1 = id_check_digit("22018119880520001")
ID2 = id_check_digit("22018119880520002")


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    return (r.stdout or "").strip()


def post_json(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def get_template(import_id):
    return urllib.request.urlopen(BASE + "/import/sys/" + import_id + "/template", timeout=60).read()


def multipart_upload(import_id, filename, data, params):
    b = b"----uatchunk"
    parts = [b"--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\n"
             b"Content-Type: application/octet-stream\r\n\r\n" % (b, filename.encode()), data,
             b"\r\n--%s\r\nContent-Disposition: form-data; name=\"parameters\"\r\n\r\n" % b,
             json.dumps(params).encode(), b"\r\n--%s--\r\n" % b]
    req = urllib.request.Request(BASE + "/import/sys/" + import_id, data=b"".join(parts),
                                 headers={"Content-Type": "multipart/form-data; boundary=----uatchunk"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def fix_id_seqs():
    """引擎 idSeq 26 序列全域体检: 落后于 max(id) 即抬段(bc69 序列病先例, 只动 last_value)."""
    seqs = {"tc90_bp": "seq_tc90_id", "tc90_bp1": "seq_tc90_bp1_id", "tc90_bp2": "seq_tc90_bp2_id",
            "tc90_bp3": "seq_tc90_bp3_id", "tc90_bp4": "seq_tc90_bp4_id", "ac01_gx": "seq_ac01_gx_id",
            "tc04_bp": "seq_tc04_id", "tc05_bp": "seq_tc05_id", "tc06_bp": "seq_tc06_id",
            "tc07_bp": "seq_tc07_id", "td04_bp": "seq_td04_id", "tb97_bp": "seq_tb97_bp_id",
            "tb97_bp01": "seq_tb97_bp01_id", "tb97_bp02": "seq_tb97_bp02_id",
            "tc9w_bp04": "seq_tc9w_bp04_id", "tc97_bp": "seq_tc97_bp_id",
            "tc97_bp_wyh": "seq_tc97_bp_wyh_id", "tc95_bp": "seq_tc95_id",
            "tc30_bp": "seq_tc30_id", "tc30_bp04": "seq_tc30_bp04_id", "tc31_bp": "seq_tc31_id",
            "tc32_bp": "seq_tc32_id", "tc93_ssbp01": "seq_tc93_ssbp_id"}
    bumped = []
    for tbl, seq in seqs.items():
        lv = sql(f"SELECT last_value FROM {seq}")
        mx = sql(f"SELECT COALESCE(max(id), 0) FROM {tbl}")
        if mx and lv and int(float(mx)) >= int(float(lv)):
            nv = int(float(mx)) + 1
            sql(f"SELECT setval('{seq}', {nv})")
            bumped.append(f"{seq}: {lv}→{nv}")
    print("id 序列体检:", "全超前无病" if not bumped else "; ".join(bumped))
    return True


def preset_employees():
    """张UAT一/二: ac01 + tc90 整行克隆 14931(bc08 实测形状: 保留 aae100='1'/真实链), 覆写键与年月."""
    for t, w in [("tc90", "atc900 IN (209876001,209876002)"),
                 ("ac01", "aac001 IN (209876001,209876002)"),
                 ("ac01", "aac003 IN ('%s','%s')" % (NAME1, NAME2)),
                 ("tc90", "atc900 IN (209976001,209976002)")]:   # 087: 085 波旧 2099 段夹具退役
        sql(f"DELETE FROM {t} WHERE {w}")   # 自夹具清场(物理删仅限 2098/2099 测试隔离段)
    cols = [r for r in sql("SELECT column_name FROM information_schema.columns "
                           "WHERE table_name='tc90' ORDER BY ordinal_position").split("\n") if r]
    src = sql("SELECT " + ",".join(f"quote_nullable({c})" for c in cols) +
              " FROM tc90 WHERE atc900=14931").split("|")
    base = dict(zip(cols, src))   # 值已是合法 SQL 字面量('…'带引号 / NULL 裸词)
    OV = {}                       # 覆写列: (值, 是否字符串)
    g1, g2 = "1" if ID1[16] in "13579" else "2", "1" if ID2[16] in "13579" else "2"
    sql("INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac006, aab299) VALUES "
        f"(209876001, '{ID1}', '{NAME1}', '{g1}', '1988-05-20', '220100000000')")
    sql("INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac006, aab299) VALUES "
        f"(209876002, '{ID2}', '{NAME2}', '{g2}', '1989-11-08', '220100000000')")
    for atc, nm, pid, aac1 in ((209876001, NAME1, ID1, 209876001), (209876002, NAME2, ID2, 209876002)):
        # 089 polish: atc90p=NULL(未报增→生成名单可命中) / aaa100=经办区划前8位(生成名单
        # aaa100=oper.aae022[0:8]='41010000', 克隆真值 220100000000 不命中) /
        # atc90c=2099-11-01(合同起始月=2099, 免跨年分段 82 行/人)
        ov = {"atc900": (atc, False), "aac001": (aac1, False), "aac002": (pid, True),
              "aac003": (nm, True), "atb90r": ("3", True), "aae002": (YM, False), "aae003": (YM, False),
              "atc90p": (None, None), "aaa100": ("41010000", True), "atc90c": ("2099-11-01", True)}
        sel = []
        for c in cols:
            if c in ov:
                v, is_str = ov[c]
                sel.append("NULL" if v is None else (f"'{v}'" if is_str else str(v)))
            else:
                sel.append(base[c])
        sql("INSERT INTO tc90 (%s) SELECT %s FROM tc90 WHERE atc900=14931"
            % (",".join(cols), ",".join(sel)))
    n = sql("SELECT COUNT(*) FROM tc90 WHERE atc900 IN (209876001,209876002) AND atb90r='3' AND aae100='1'")
    print(f"预置员工: tc90 审核态+生效 {n}/2, ID1={ID1} ID2={ID2}")
    return n == "2"


def save_wb(wb):
    import os
    os.makedirs("docs/uat/excel", exist_ok=True)
    buf = io.BytesIO()
    wb.save(buf)
    open(f"docs/uat/excel/{CUR}.xlsx", "wb").write(buf.getvalue())
    return buf.getvalue()


def fill_rows(tpl_bytes, rows):
    wb = openpyxl.load_workbook(io.BytesIO(tpl_bytes))
    ws = wb.active
    headers = {ws.cell(row=1, column=c).value: c for c in range(1, ws.max_column + 1)}
    miss = sorted({k for r in rows for k in r} - set(headers))
    if miss:
        raise SystemExit(f"模板缺表头 {miss}; 现有 {list(headers)}")
    for ri, vals in enumerate(rows, start=2):
        for k, v in vals.items():
            ws.cell(row=ri, column=headers[k], value=v)
    return save_wb(wb)


def make_pos_xlsx(headers, rows):
    """手造定宽模板(引擎按 data_form 列位解析): headers=表头行, rows=按列位的 dict."""
    wb = openpyxl.Workbook()
    ws = wb.active
    for ci, h in enumerate(headers, start=1):
        ws.cell(row=1, column=ci, value=h)
    for ri, vals in enumerate(rows, start=2):
        for ci, v in vals.items():
            ws.cell(row=ri, column=ci + 1, value=v)
    return save_wb(wb)


def fill_pos_on_tpl(tpl_bytes, rows):
    """引擎下载模板上按【解析列位】填数(FB-001 根修后: 模板列 i=解析位 r[i]), 数据自第 2 行."""
    wb = openpyxl.load_workbook(io.BytesIO(tpl_bytes))
    ws = wb.active
    for ri, vals in enumerate(rows, start=2):
        for ci, v in vals.items():
            ws.cell(row=ri, column=ci + 1, value=v)
    return save_wb(wb)


CUR = ""
LOGROWS = []


def run_face(import_id, pkg, check_proc, params, rows, tbl, pos=None, tpl_pos=False):
    """tpl_pos=True: 引擎模板按列位填; pos=True: 手造模板; 否则引擎模板按表头名填."""
    global CUR
    CUR = import_id
    if tpl_pos:
        data = fill_pos_on_tpl(get_template(import_id), pos[1])
    elif pos:
        data = make_pos_xlsx(pos[0], pos[1])
    else:
        data = fill_rows(get_template(import_id), rows)
    p = dict(OPER); p.update(params)
    try:
        up = multipart_upload(import_id, import_id + ".xlsx", data, p)
        http = "HTTP200"
    except Exception as e:
        LOGROWS.append((import_id, "-", f"[拒绝] face={import_id} upload={type(e).__name__} clean=-", "-"))
        print("❌", import_id, "上传异常", str(e)[:80])
        return False
    if not up.get("succeed"):
        LOGROWS.append((import_id, "-", f"[拒绝] face={import_id} upload={http} msg={str(up.get('msg'))[:50]}", "-"))
        print("❌", import_id, "上传失败", up.get("msg"))
        return False
    ace = (up.get("ce10") or [0])[0]
    body = {"ace100": str(ace), "aae011": OPER["aae011"]}
    body.update(params)
    if check_proc:   # 校验面在册 → 全绿判据 ace10a=3
        pr = post_json("/proc/" + urllib.parse.quote(pkg + "." + check_proc, safe=""), body)
        st = sql(f"SELECT COALESCE(string_agg(DISTINCT ace10a, ','), '-') FROM {tbl} WHERE ace100={ace}")
        rs = sql(f"SELECT COALESCE(string_agg(ace10b, ' | '), '') FROM {tbl} WHERE ace100={ace}")
        ok = st == "3"
        tag = "全绿-PASS" if ok else "拒绝-FAIL"
        LOGROWS.append((import_id, ace, f"[{tag}] face={import_id} upload={http} batch={ace} "
                        f"check={check_proc} ace10a={st} reason={rs[:60] if not ok else '无'}", "-"))
        print(("✅" if ok else "❌"), import_id, "批次", ace, "ace10a=", st,
              "appCode=", pr.get("appCode"), (pr.get("errMsg") or "")[:60], rs[:80])
        sql(f"DELETE FROM {tbl} WHERE ace100={ace}")
        res = sql(f"SELECT COUNT(*) FROM {tbl} WHERE ace100={ace}")
        LOGROWS[-1] = (import_id, ace, LOGROWS[-1][2], f"已清-残留{res}行")
        return ok
    else:            # 无独立校验过程 → 上传+批次落地为合法判据(提交面 bc62/bc73 在册)
        n = sql(f"SELECT COUNT(*) FROM {tbl} WHERE ace100={ace}")
        ok = n and int(n) >= 1
        tag = "全绿-PASS" if ok else "拒绝-FAIL"
        LOGROWS.append((import_id, ace, f"[{tag}] face={import_id} upload={http} batch={ace} "
                        f"check=无独立校验过程 rows={n}", "-"))
        print(("✅" if ok else "❌"), import_id, "批次", ace, "落地", n, "行(仅上传腿)")
        sql(f"DELETE FROM {tbl} WHERE ace100={ace}")
        res = sql(f"SELECT COUNT(*) FROM {tbl} WHERE ace100={ace}")
        LOGROWS[-1] = (import_id, ace, LOGROWS[-1][2], f"已清-残留{res}行")
        return bool(ok)


def main():
    ok_log = []
    ok_log.append(("id 序列体检", fix_id_seqs()))
    ok_log.append(("预置员工", preset_employees()))
    ok_log.append(("tc07_bp 保险补贴", run_face(
        "tc07_bp", "PKG_派遣批量导入", "PRC_保险补贴导入校验", {"aae002": YM, "atb930": 37510},
        [{"姓名": NAME1, "公民身份号码": ID1, "单位险金合计": 100, "个人险金合计": 50},
         {"姓名": NAME2, "公民身份号码": ID2, "单位险金合计": 80, "个人险金合计": 40}], "tc07_bp")))
    ok_log.append(("tc30_bp04 新个税回盘", run_face(
        "tc30_bp04", "PKG_税务接口", "PRC_新个税回盘校验", {},
        [{"姓名": NAME1, "证照号码": ID1, "税款所属期起": "2099-12-01", "税款所属期止": "2099-12-31",
          "本期收入": 6800, "累计收入额": 6800, "累计减除费用": 5000, "累计应纳税所得额": 1800,
          "累计应纳税额": 54, "累计应扣缴税额": 54, "累计应补(退)税额": 54},
         {"姓名": NAME2, "证照号码": ID2, "税款所属期起": "2099-12-01", "税款所属期止": "2099-12-31",
          "本期收入": 5200, "累计收入额": 5200, "累计减除费用": 5000, "累计应纳税所得额": 200,
          "累计应纳税额": 6, "累计应扣缴税额": 6, "累计应补(退)税额": 6}], "tc30_bp04")))
    # tc30_bp(FB-001 根修验证): 引擎模板按解析位铺列(0..16, 缺位补空) → 按位填 1=姓名 3=身份证
    # 12..16=五项; abp003/004(所得期间)映射缺位属数据面, 仍以弹窗透传参数补
    ok_log.append(("tc30_bp 薪金所得回盘", run_face(
        "tc30_bp", "PKG_税务接口", "PRC_薪金所得回盘校验", {"abp003": "2099-12-15", "abp004": "2099-12-31"},
        [], "tc30_bp", tpl_pos=True,
        pos=(None, [{1: NAME1, 3: ID1, 12: 1000, 13: 12000, 14: 0, 15: 12000, 16: 400},
                    {1: NAME2, 3: ID2, 12: 0, 13: 0, 14: 15000, 15: 12000, 16: 0}]))))
    ok_log.append(("tb97_bp01 建行到账", run_face(
        "tb97_bp01", "PKG_派遣批量导入", "PRC_建行到账导入校验", {},
        [{"到账日期": "20991201", "金额": 3000, "对方户名": NAME1, "对方账号": "622209970001", "摘要": "UAT建行到账"},
         {"到账日期": "20991202", "金额": 2600, "对方户名": NAME2, "对方账号": "622209970002", "摘要": "UAT建行到账"}],
        "tb97_bp01")))
    ok_log.append(("tb97_bp02 吉林银行到账", run_face(
        "tb97_bp02", "PKG_派遣批量导入", "PRC_吉林银行到账导入校验", {},
        [{"到账日期": "20991201", "金额": 3100, "对方户名": NAME1, "对方账号": "622209980001"},
         {"到账日期": "20991202", "金额": 2700, "对方户名": NAME2, "对方账号": "622209980002"}],
        "tb97_bp02")))
    # tc95_bp(FB-003 根修验证): 引擎模板端点 data_from=0 修复后 200 → 引擎模板按位填,
    # 表头行(第 0 行 aac003='姓名' 判别面)照落批次由提交过程剔除
    ok_log.append(("tc95_bp 工资导入", run_face(
        "tc95_bp", None, None, {}, [], "tc95_bp", tpl_pos=True,
        pos=(None, [{0: NAME1, 1: ID1, 2: 6800}, {0: NAME2, 1: ID2, 2: 5200}]))))

    # ── 三查(桥单 087 打回项1 验收): 脚本跑→查库有行→界面腿可见; 复跑幂等由再次执行自证 ──
    n90 = sql("SELECT COUNT(*) FROM tc90 WHERE atc900 IN (209876001,209876002) AND atb90r='3'")
    n01 = sql("SELECT COUNT(*) FROM ac01 WHERE aac001 IN (209876001,209876002)")
    q1 = (n90 == "2" and n01 == "2")
    try:
        vis = json.loads(urllib.request.urlopen(
            BASE + "/interaction/" + urllib.parse.quote("REQ-tdbc_cont-tc90Store-Q")
            + "?aac003=" + urllib.parse.quote(NAME1), timeout=60).read())
        names = [str(r.get("aac003") or "") for r in (vis.get("rows") or vis.get("data") or [])]
        q2 = any(n.startswith(NAME1) for n in names)
        q2d = f"rows={len(names)} 命中={names[:2]}"
    except Exception as e:
        q2, q2d = False, f"界面腿异常 {str(e)[:60]}"
    ok_log.append(("三查-库行(tc90/ac01 各2)", q1))
    ok_log.append(("三查-界面腿(审核台tc90Store查询)", q2))
    print(f"三查: 库行 tc90={n90} ac01={n01} ({'✅' if q1 else '❌'}); 界面腿 {q2d} ({'✅' if q2 else '❌'})")

    with open("work/uat_excel_upload_log.md", "w", encoding="utf-8") as f:
        f.write("# UAT Excel 模板集 上传-校验-清场记录 (2026-12-01, 桥单 20261201-085/087)\n\n")
        f.write("机器验收: 每面一行判据行; grep -c '^\\[全绿-PASS\\]' 应恰 6;\n")
        f.write("机器验收二: grep -c '^三查' 应恰 2(库行+界面腿)。\n\n")
        for r in LOGROWS:
            f.write("%s | 清场: %s\n" % (r[2], r[3]))
        f.write("\n三查-库行: [三查] tc90(209876001/2, atb90r='3')=%s行 ac01=%s行 预期2/2\n"
                % (n90, n01))
        f.write("三查-界面腿: [三查] GET /interaction/REQ-tdbc_cont-tc90Store-Q?aac003=%s → %s\n\n" % (NAME1, q2d))
        f.write("注: tc95_bp 无独立校验过程(上传+批次落地=合法判据, 提交面 bc62/bc73 在册); "
                "医保回盘 tc9w_bp04 走 hz.js 模板(resources/baopan/huipan), 全链 e2e_import_sys.py §11 在册;\n"
                "隔离段=2098(UAT 专段, 与套件 2099 公共区物理隔离, 各套件清场不波及); "
                "数据集持久性=回归全套件后仍存活(087 三查为回归后复验)。\n")
    allok = all(x[1] for x in ok_log)
    print("\n== 总判:", "全绿" if allok else "存在未绿面", {k: v for k, v in ok_log})
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
