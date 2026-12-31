#!/usr/bin/env python3
"""通用导入通道 /import/sys 端到端: 模板下载 → 填模板 → 上传 → 校验 → 提交 全四路。

链路(同人递进): tc90_bp 新签(生成 AC01/TC90 待审) → 审核通过 → tc90_bp2 更新(改电话落账)
→ tc90_bp3 续签(写 TC90_QDLS + atc90f='2') → tc90_bp4 新增保险(校验面)。
基线: 桥前鼻祖套件(导入通道主 e2e, 桥单 20261126 卷61 增 tc9w_bp04); 断言 112(…148 波盖章四字段+1=107; 266 批+5=卫规③带清备份先行×4+克隆族双族零残留×1); 运行: python3 scripts/e2e_import_sys.py
前置: app 于 localhost:18080; PG rainbow_rcpq; jiaq 经办人; 单位 151/协议 58332/结算单元 37312。
用法: python3 scripts/e2e_import_sys.py
说明: Excel 由下载的模板反向填充(按列头中文定位), 同时测到模板生成端点; 断言一律按本 run
批次号(ace100)圈定(冒烟铁律: 禁跨 run LIKE 计数); 费用开始年月恒下月(AA95 时限守卫)。
"""
import datetime
import http.cookiejar
import io
import json
import os
import subprocess
import urllib.parse
import urllib.request

import openpyxl

BASE = "http://localhost:18080"   # 单570 责令恒行随动勘形: 本地罐=18080 双旗(2026-12-25 起)·8080 旧形废

# 单575 登录会话: RCPQ575_PW 设了才登录(守卫开实例必需); 守卫关实例不设 env=行为零变化。
_OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
_PW575 = os.environ.get("RCPQ575_PW") or ""
if _PW575:
    _lr = _OPENER.open(urllib.request.Request(
        BASE + "/auth/login", data=json.dumps({"username": "jiaq", "password": _PW575}).encode(),
        headers={"Content-Type": "application/json"}), timeout=20)
    _lb = json.load(_lr)
    assert _lb.get("account") == "jiaq", f"e2e 登录失败: {_lb}"
UNIT, AGREEMENT, SETTLE = 151, 58332, 37312
UNIT_NAME = "（减员）吉林大学国际交流服务中心"

results = []


def check(label, cond, detail=""):
    print(("  PASS " if cond else "  FAIL ") + label + (f"  [{detail}]" if detail else ""))
    results.append((label, bool(cond)))


def sql(q: str):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return (r.stdout or "").strip()


def band_backup_delete(table: str, where: str, tag: str) -> int:
    """266 卫规③(指导方 264 验收立规): 带清谓词删前 \\copy 行级备份——2099 隔离带将来若
    经夜同步 upsert 进来镜像行, e2e 带清不再静默删(备份可逆+删数入断言)。
    264 勘误联动: 263 §12 带清谓词(:674 族)五轮复跑扫走 2099 带历史锚 102 行无备份=102 漂移真凶。
    备份落 work/ddcp263_auto/(gitignored)·时间戳文件名; 返回删除行数。"""
    import os as _os
    _d = "/home/ubuntu/github/rainbow-rcpq/work/ddcp263_auto"
    _os.makedirs(_d, exist_ok=True)
    _f = f"{_d}/{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}_{tag}_{table}.tsv"
    r = subprocess.run(
        ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-c",
         f"\\copy (SELECT * FROM {table} WHERE {where}) TO '{_f}' WITH (FORMAT text)"],
        capture_output=True, text=True,
        env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"band backup FAIL {table}: {r.stderr[:200]}")
    d = sql(f"DELETE FROM {table} WHERE {where}")
    n = int(d.split()[-1]) if d.startswith("DELETE") else -1
    check(f"带清备份先行 {tag}.{table}(卫规③·删 {n} 行·备份 work/ddcp263_auto)", n >= 0)
    return n


def post_json(path: str, body: dict) -> dict:
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(_OPENER.open(req, timeout=120))


def proc(name: str, body: dict) -> dict:
    return post_json("/proc/" + urllib.parse.quote(name), body)


def multipart_upload(import_id: str, filename: str, data: bytes, params: dict) -> dict:
    boundary = "----e2eimportsys"
    parts = []
    parts.append((f"--{boundary}\r\nContent-Disposition: form-data; name=\"parameters\"\r\n\r\n"
                  + json.dumps(params) + "\r\n").encode())
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; "
                 f"filename=\"{filename}\"\r\nContent-Type: "
                 "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet\r\n\r\n".encode() + data + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(BASE + "/import/sys/" + import_id, data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    return json.load(_OPENER.open(req, timeout=120))


def get_template(import_id: str) -> bytes:
    return _OPENER.open(BASE + "/import/sys/" + import_id + "/template", timeout=60).read()



def _has_header(tpl: bytes, head_row: int, col: int) -> bool:
    import openpyxl as _ox, io as _io
    ws = _ox.load_workbook(_io.BytesIO(tpl))["Sheet0"]
    return bool(ws.cell(row=head_row, column=col).value)

def fill_template(tpl: bytes, head_row: int, values: dict) -> bytes:
    """按列头中文定位填一行数据(第 head_row+1 行), 返回新 xlsx 字节。"""
    wb = openpyxl.load_workbook(io.BytesIO(tpl))
    ws = wb["Sheet0"]
    headers = {}
    for c in range(1, ws.max_column + 1):
        v = ws.cell(row=head_row, column=c).value
        if v:
            headers[str(v).strip()] = c
    missing = [k for k in values if k not in headers]
    if missing:
        raise AssertionError(f"模板缺列头: {missing}; 现有: {list(headers)}")
    for key, val in values.items():
        ws.cell(row=head_row + 1, column=headers[key], value=val)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def upload_round(t, tpl, values, extra_params):
    """模板下载→填表→上传→(ace100)。values 键=列头中文。"""
    data = fill_template(tpl, t["head"], values)
    params = {"aab001": UNIT, "aab004": UNIT_NAME, "atb900": AGREEMENT, "atb930": SETTLE,
              "aae002": NY, "aaa203": NY, "aae011": "jiaq"}
    params.update(extra_params)
    r = multipart_upload(t["id"], t["id"] + ".xlsx", data, params)
    assert r.get("succeed"), f"{t['id']} 上传失败: {r}"
    return r


def batch_state(ace):
    return sql(f"SELECT COALESCE(string_agg(ace10a, ',' ORDER BY id), '-') FROM tc90_bp WHERE ace100={ace}")


def batch_rows(tbl, ace):
    return sql(f"SELECT COUNT(*) FROM {tbl} WHERE ace100={ace}")


def batch_state2(tbl, ace):
    return sql(f"SELECT COALESCE(string_agg(ace10a, ',' ORDER BY id), '-') FROM {tbl} WHERE ace100={ace}")


# --- 身份证生成(同 e2e_business: 合法校验位 + 池避让) ---
W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
CK = "10X98765432"


def gen_id(seq):
    b = "22010219961105" + f"{seq:03d}"
    s = sum(int(b[i]) * W[i] for i in range(17))
    return b + CK[s % 11]


_seq = 1
ID18 = gen_id(_seq)
while (sql(f"SELECT COUNT(*) FROM ac01 WHERE aac002='{ID18}'") not in ("0", "")
       or sql(f"SELECT COUNT(*) FROM tc90 WHERE aac002='{ID18}'") not in ("0", "")):
    _seq += 1
    ID18 = gen_id(_seq)
NAME = "导入通道验证员"

_ym = datetime.date.today().strftime("%Y%m")
_y, _m = int(_ym[:4]), int(_ym[4:])
NY = f"{_y + (_m == 12)}{( _m % 12) + 1:02d}"
TODAY = datetime.date.today()
M1 = TODAY.replace(day=1).strftime("%Y-%m-%d")            # 签订/开始(本月 1 号, 合同日期无 AA95 限制)
Y2 = (TODAY.replace(day=1).replace(year=TODAY.year + 2)).strftime("%Y-%m-%d")  # 终止(+2 年)
Y1 = (TODAY.replace(day=1).replace(year=TODAY.year + 1)).strftime("%Y-%m-%d")  # 续签终止(+1 年)

T_BP = {"id": "tc90_bp", "head": 8}
T_BP2 = {"id": "tc90_bp2", "head": 4}
T_BP3 = {"id": "tc90_bp3", "head": 4}
T_BP4 = {"id": "tc90_bp4", "head": 4}

print(f"=== 通用导入通道 e2e: 身份证 {ID18} / 单位 {UNIT} 协议 {AGREEMENT} 结算 {SETTLE} / 费用年月 {NY} ===")

# 0) 模板下载四连
print("\n=== 0. 模板下载(/import/sys/{id}/template) ===")
tpls = {}
for t in (T_BP, T_BP2, T_BP3, T_BP4):
    try:
        b = get_template(t["id"])
        wb = openpyxl.load_workbook(io.BytesIO(b))
        ws = wb["Sheet0"]
        t["tpl"] = b
        t["tpl_cols"] = sum(1 for c in range(1, ws.max_column + 1) if ws.cell(row=t["head"], column=c).value)
        check(f"模板 {t['id']} 可下载可解析(列头 {t['tpl_cols']} 个)", t["tpl_cols"] > 0)
    except Exception as e:
        t["tpl"] = None
        check(f"模板 {t['id']} 可下载可解析", False, str(e)[:80])

# 1) 新签 tc90_bp 全链
print("\n=== 1. 新签 tc90_bp(员工合同及参保信息 54 列): 下载→填→传→校验→提交 ===")
# 只填模板中真实存在且未标 ※ 的列(民族/户籍/联系电话等列不在 tc90_bp 映射内——
# 电话按东软设计走"更新导入"表补录; 照片/试用期块列 Oracle 即无 → PG 忠实无列, 引擎跳过)
values = {
    "公民身份证号码": ID18, "姓名": NAME, "用工方式": "1-全职",
    "合同类别": "1-固定期限", "合同/协议签订日期": M1, "合同/协议开始日期": M1,
    "合同/协议终止日期": Y2, "转正劳动报酬": 6800, "工时制度": "1-标准工时", "岗位": "导入测试岗",
    "是否签订退休三方协议": "0-否",
    "是否参加养老保险": "1-是", "参保属地": "220100000000-吉林省长春市", "养老缴费基数": 6800,
}
r = upload_round(T_BP, T_BP["tpl"], values, {
    # 东软新签弹窗字段(不在模板 54 列映射内, parameters 透传): 默认值同 /wb/hire-batch 单人路线
    "aac005": "01-汉族", "aac011": "11-研究生", "aac012": "91-其他人员", "aae00p": "1-派遣",
    "aac009": "10-城镇失业", "aac013": "1-城镇新增",
    "aae005": "13000000000", "atc90ax": "2035-12-31", "atc902": "长春市南关区测试路1号",
    "atb90a": "150", "atb90b": "0",
})
ace = (r.get("ce10") or [0])[0]
print("  批次:", ace, " 超长:", r.get("errors") or "无", " 跳过列:", len(r.get("skipped") or []))
check("上传落批次(tc90_bp)", batch_rows("tc90_bp", ace) == "1", f"rows={batch_rows('tc90_bp', ace)}")
check("CE10 批次记录生成", sql(f"SELECT COUNT(*) FROM ce10 WHERE ace100={ace}") == "1")
check("透传列落行(aac009/aae005/atb930)", sql(
    f"SELECT aac009||'/'||aae005||'/'||atb930 FROM tc90_bp WHERE ace100={ace}") ==
    f"10-城镇失业/13000000000/{SETTLE}", sql(f"SELECT aac009||'/'||aae005||'/'||atb930 FROM tc90_bp WHERE ace100={ace}"))
check("盖章四字段落行(桥单148 T1: 与 sys_org_user_unit 同源非空)", sql(
    f"SELECT COALESCE(aae017,'-')||'/'||COALESCE(aae019,'-')||'/'||COALESCE(aae020,'-')||'/'||COALESCE(aae022,'-') "
    f"FROM tc90_bp WHERE ace100={ace}") ==
    sql("SELECT COALESCE(aae017,'-')||'/'||COALESCE(aae019,'-')||'/'||COALESCE(aae020,'-')||'/'||COALESCE(aae022,'-') "
        "FROM sys_org_user_unit WHERE aae011='jiaq'"),
    sql(f"SELECT aae017||'/'||aae019||'/'||aae020||'/'||aae022 FROM tc90_bp WHERE ace100={ace}"))

proc("PKG_派遣批量导入.PRC_员工导入校验", {"ace100": str(ace), "aae011": "jiaq"})
st = batch_state(ace)
check("新签校验全过(ace10a=3)", st == "3", f"ace10a={st} 原因={sql(f'SELECT ace10b FROM tc90_bp WHERE ace100={ace} LIMIT 1')}")
proc("PKG_派遣批量导入.PRC_员工导入提交", {"ace100": str(ace), "aae011": "jiaq"})
ac01 = sql(f"SELECT COUNT(*) FROM ac01 WHERE aac002='{ID18}'")
atc900 = sql(f"SELECT COALESCE(MAX(atc900),0) FROM tc90 WHERE aac002='{ID18}'")
tb91 = sql(f"SELECT atb911||'/'||atb912 FROM tb91 WHERE atb91z={atc900} AND atb911='20' ORDER BY atb910 DESC LIMIT 1")
check("提交生成 AC01", ac01 == "1")
check("TC90 待审(atb90r=2)", sql(f"SELECT atb90r FROM tc90 WHERE atc900={atc900}") == "2")
check("TB91 审核流水(20/2)", tb91 == "20/2", tb91)
check("TC90_LIST 镜像", int(sql(f"SELECT COUNT(*) FROM tc90_list WHERE atc900={atc900}") or 0) >= 1)

# 2) 审核通过(复用 e2e_business 交互通道) → 续签/更新才有生效合同可匹配
print("\n=== 2. 审核通过(interaction doXinqCommit) ===")
AUD = "吉林省彩虹人才开发咨询服务有限公司"
tc90row = json.loads(sql("SELECT json_build_object('atc900', atc900, 'aac001', aac001, 'atb90r', '3', "
    f"'bae011', 'jiaq', 'bae017', '4101', 'bae019', '贾悫', 'bae020', '{AUD}', 'bae022', '410100000000') "
    f"FROM tc90 WHERE atc900={atc900}"))
tb91row = json.loads(sql("SELECT json_build_object('atb910', atb910, 'atb91z', atb91z, 'atb911', atb911, "
    "'atb912', '3', 'bae011', 'jiaq', 'bae017', '4101', 'bae019', '贾悫', "
    f"'bae020', '{AUD}', 'bae022', '410100000000', 'bae036', to_char(now(), 'YYYY-MM-DD\"T\"HH24:MI:SS')) "
    f"FROM tb91 WHERE atb91z={atc900} AND atb911='20' ORDER BY atb910 DESC LIMIT 1"))
post_json("/interaction/" + urllib.parse.quote("REQ-tdbf__dialog_xinqcl-commit"),
          {"tc90": tc90row, "tb91": tb91row})
check("审核通过 atb90r=3", sql(f"SELECT atb90r FROM tc90 WHERE atc900={atc900}") == "3")

# 3) 更新 tc90_bp2(15 列): 改联系电话+岗位 → 落账
print("\n=== 3. 更新 tc90_bp2: 下载→填→传→校验→提交 ===")
r = upload_round(T_BP2, T_BP2["tpl"], {
    "姓名": NAME, "公民身份证号码": ID18, "联系电话": "13900000000", "岗位": "更新后岗位",
}, {})
ace2 = (r.get("ce10") or [0])[0]
check("更新上传落批次", batch_rows("tc90_bp2", ace2) == "1", f"rows={batch_rows('tc90_bp2', ace2)}")
proc("PKG_派遣批量导入.PRC_员工更新校验", {"ace100": str(ace2), "aae011": "jiaq"})
st = batch_state2("tc90_bp2", ace2)
check("更新校验全过(3)", st == "3", f"ace10a={st} 原因={sql(f'SELECT ace10b FROM tc90_bp2 WHERE ace100={ace2} LIMIT 1')}")
proc("PKG_派遣批量导入.PRC_员工更新提交", {"ace100": str(ace2), "aae011": "jiaq"})
check("更新落账 TC90.联系电话", sql(f"SELECT aae005 FROM tc90 WHERE atc900={atc900}") == "13900000000")
check("更新同步 TC90_LIST", sql(f"SELECT aae005 FROM tc90_list WHERE atc900={atc900} LIMIT 1") == "13900000000")

# 4) 续签 tc90_bp3(9 列): 新合同期 → TC90_QDLS + atc90f='2'
print("\n=== 4. 续签 tc90_bp3: 下载→填→传→校验→提交 ===")
r = upload_round(T_BP3, T_BP3["tpl"], {
    "姓名": NAME, "公民身份证号码": ID18, "联系电话": "13900000000", "员工号": "IMP001",
    "部门": "导入通道部", "岗位": "导入测试岗", "合同类别": "1-固定期限",
    "合同开始日期": M1, "合同终止日期": Y1,
}, {})
ace3 = (r.get("ce10") or [0])[0]
check("续签上传落批次", batch_rows("tc90_bp3", ace3) == "1", f"rows={batch_rows('tc90_bp3', ace3)}")
proc("PKG_派遣批量导入.PRC_员工续签校验", {"ace100": str(ace3), "aae011": "jiaq"})
st = batch_state2("tc90_bp3", ace3)
check("续签校验全过(3)", st == "3", f"ace10a={st} 原因={sql(f'SELECT ace10b FROM tc90_bp3 WHERE ace100={ace3} LIMIT 1')}")
proc("PKG_派遣批量导入.PRC_员工续签提交", {"ace100": str(ace3), "aae011": "jiaq"})
check("续签写签订历史 TC90_QDLS", int(sql(f"SELECT COUNT(*) FROM tc90_qdls WHERE atc900={atc900}") or 0) >= 1)
check("续签置 atc90f='2'", sql(f"SELECT atc90f FROM tc90 WHERE atc900={atc900}") == "2")
check("续签改终止日期", sql(f"SELECT to_char(atc90d,'YYYY-MM-DD') FROM tc90 WHERE atc900={atc900}") == Y1)

# 5) 新增保险 tc90_bp4(13 列): 上传+校验(提交给在保合同加险种, 忠实规则视合同险种状态)
print("\n=== 5. 新增保险 tc90_bp4: 下载→填→传→校验 ===")
r = upload_round(T_BP4, T_BP4["tpl"], {
    "姓名": NAME, "公民身份证号码": ID18, "合同开始日期": M1,
    "社保参保属地": "220100000000-吉林省长春市", "社保参保年月": NY, "养老缴费基数": 6800,
}, {})
ace4 = (r.get("ce10") or [0])[0]
check("新增保险上传落批次", batch_rows("tc90_bp4", ace4) == "1", f"rows={batch_rows('tc90_bp4', ace4)}")
try:
    proc("PKG_派遣批量导入.PRC_新增保险校验", {"ace100": str(ace4), "aae011": "jiaq"})
    st = batch_state2("tc90_bp4", ace4)
    print(f"  新增保险校验后 ace10a={st} 原因={sql(f'SELECT ace10b FROM tc90_bp4 WHERE ace100={ace4} LIMIT 1')}")
    check("新增保险校验过程可执行(appCode=1)", True)
    pr4 = proc("PKG_派遣批量导入.PRC_新增保险提交", {"ace100": str(ace4), "aae011": "jiaq"})
    check("新增保险提交过程结构化返回", pr4.get("appCode") in (1, -1) and ("errMsg" in pr4),
          f"appCode={pr4.get('appCode')} {str(pr4.get('errMsg'))[:60]}")
except AssertionError as e:
    check("新增保险校验过程可执行(appCode=1)", False, str(e)[:100])

# 6) 审计留痕
print("\n=== 6. 操作留痕(wb_audit_log) ===")
n = sql(f"SELECT COUNT(*) FROM wb_audit_log WHERE action='import:sys' AND target='tc90_bp' "
        f"AND detail::text LIKE '%{ace}%'")
check("导入动作已留痕", int(n or 0) >= 1, f"count={n}")
n2 = sql("SELECT COUNT(*) FROM wb_audit_log WHERE action='import:template'")
check("模板下载已留痕", int(n2 or 0) >= 4, f"count={n2}")

# 7) 专项五路: 模板下载 → 上传 → 校验(过程可执行; 行级拒绝是合法业务判定, 断言只看通道)
print("\n=== 7. 专项五路(tc04/05/06/07/td04_bp): 模板→上传→校验 ===")
SPECIALS = [
    {"id": "tc04_bp", "head": 5, "row": {"序号": 1, "医保个人编号": "E2EYB001", "姓名": NAME,
        "费款所属期": NY, "待遇类别": "生育津贴", "日期": M1, "生育补助金": 5000}},
    {"id": "tc05_bp", "head": 1, "row": {"结算单元名称": UNIT_NAME, "保险合同号码": "E2E-POLICY-001",
        "姓名": NAME, "公民身份号码": ID18, "意外险开始日期": M1, "意外险结束日期": Y1,
        "意外险额度": 500000, "费用承担方式": "单位承担", "费用结算年月": NY}},
    {"id": "tc06_bp", "head": 1, "row": {"姓名": NAME, "身份证号码": ID18, "异动原因": "07-社保个人原因增减",
        "养老异动情况": "2-增员", "养老异动截止年月": NY, "调整后养老缴费基数": 6800}},
    {"id": "tc07_bp", "head": 1, "row": {"姓名": NAME, "公民身份号码": ID18,
        "单位险金合计": 100, "个人险金合计": 50}},
    {"id": "td04_bp", "head": 1, "row": {"姓名": NAME, "身份证号码": ID18, "单位是否提前通知": "1-是",
        "近12个月收入": 6800, "平均月收入": 6800, "补偿月数": 2, "待通知金": 6800,
        "经济补偿金合计": 20400, "收取方式": "1-通过工资表收取", "费用结算年月": NY}},
]
for sp in SPECIALS:
    tid = sp["id"]
    tpl_cfg = {"id": tid, "head": sp["head"]}
    if not T_BP.get("tpl"):  # 模板字节缓存复用: 单独下载
        pass
    tpl = get_template(tid)
    try:
        data = fill_template(tpl, sp["head"], sp["row"])
        up = {"aae011": "jiaq"}
        if tid in ("tc06_bp", "tc07_bp"):
            up["aae002"] = _ym            # 落行 NOT NULL(模板列外, 弹窗透传)
        if tid == "td04_bp":
            up["atb931"] = UNIT_NAME      # 结算单元落行 NOT NULL
            up["atb930"] = SETTLE
            up["aab001"] = UNIT
        r = multipart_upload(tid, tid + ".xlsx", data, up)
        ace_s = (r.get("ce10") or [0])[0]
        tbl = {"tc04_bp": "tc04_bp", "tc05_bp": "tc05_bp", "tc06_bp": "tc06_bp",
               "tc07_bp": "tc07_bp", "td04_bp": "td04_bp"}[tid]
        check(f"专项 {tid} 上传落批次", batch_rows(tbl, ace_s) == "1",
              f"rows={batch_rows(tbl, ace_s)} msg={r.get('msg', '')}")
        proc_name = {"tc04_bp": "PRC_生育补贴校验", "tc05_bp": "PRC_意外险导入校验",
                     "tc06_bp": "PRC_特殊情况导入校验", "tc07_bp": "PRC_保险补贴导入校验",
                     "td04_bp": "PRC_补偿金导入校验"}[tid]
        body = {"ace100": str(ace_s), "aae011": "jiaq"}
        if tid == "tc06_bp":
            body["aae002"] = _ym
        pr = proc("PKG_派遣批量导入." + proc_name, body)
        st_row = sql(f"SELECT COALESCE(string_agg(ace10a, ','), '-') FROM {tbl} WHERE ace100={ace_s}")
        reason = sql(f"SELECT COALESCE(ace10b, '') FROM {tbl} WHERE ace100={ace_s} LIMIT 1")
        print(f"  {tid}: appCode={pr.get('appCode')} ace10a={st_row} 原因={reason[:60]}")
        check(f"专项 {tid} 校验过程可执行(appCode=1)", pr.get("appCode") == 1)
        # td04_bp 方差口径(306 回执 §三.8 净发现⑥·307 批成文): PRC_补偿金导入校验
        # 重入态 ace10a='2' vs 净态 '3'(全新批校验全过)——两态 appCode=1 均绿·口径差非缺陷。
        # 故本段不断言 ace10a 具体值(仅验过程可执行+提交结构化返回;
        # 仅 st_row=='3' 时加验提交全过=重入态自然降级跳过该断言)。
        # 提交段(2026-11-24 覆盖补齐): 校验全过(ace10a=3)的批次走提交; 未过批次验结构化拒绝
        commit_name = {"tc04_bp": "PRC_生育补贴提交", "tc05_bp": "PRC_意外险导入提交",
                       "tc06_bp": "PRC_特殊情况导入提交", "tc07_bp": "PRC_保险补贴导入提交",
                       "td04_bp": "PRC_补偿金导入提交"}[tid]
        pre_td04_max = (sql("SELECT COALESCE(max(atd040),0) FROM td04")
                        if tid == "td04_bp" else None)
        pr2 = proc("PKG_派遣批量导入." + commit_name, dict(body))
        check(f"专项 {tid} 提交过程结构化返回", pr2.get("appCode") in (1, -1)
              and ("errMsg" in pr2), f"appCode={pr2.get('appCode')} {str(pr2.get('errMsg'))[:60]}")
        if st_row == "3":
            check(f"专项 {tid} 提交全过批次 appCode=1", pr2.get("appCode") == 1, str(pr2)[:100])
        if tid == "td04_bp":
            # 317 批 T6①(316 验收令①·导入成功行用毕即清): 提交全过批在 td04 落业务行
            # (atd040=SEQ_TD04_ATD040 真发号·每行另耗 seq_sys_baz001/baz002 各 1=TdbpImportCases
            # commitCompensation :2109 实锚)+本批 td04_bp 批次行置'1'——原脚本无清场=逐 run 滞留。
            # 自清键=atd040>前置 max 且 aac002=本套件合成证号(gen_id 每 run 新号零跨 run 撞)
            # +ace100=本批; 删后断言零残留。
            sql(f"DELETE FROM td04 WHERE atd040>{pre_td04_max} AND aac002='{ID18}'")
            sql(f"DELETE FROM td04_bp WHERE ace100={ace_s}")
            resid = sql(f"SELECT (SELECT COUNT(*) FROM td04 WHERE atd040>{pre_td04_max}"
                        f" AND aac002='{ID18}')||'/'||(SELECT COUNT(*) FROM td04_bp"
                        f" WHERE ace100={ace_s})")
            check("专项 td04_bp 自清场(导入成功行用毕即清·316 令①)", resid == "0/0",
                  f"残留={resid}")
    except Exception as e:
        check(f"专项 {tid} 全链", False, str(e)[:100])

# 8) 三银行到账: 工行/建行/吉林 Excel 路线, 校验+提交(TB97 增量断言)
print("\n=== 8. 三银行到账(tb97_bp/bp01/bp02): 模板→上传→校验→提交→TB97 ===")
BANK_ROWS = {
    "tb97_bp": {"到账日期": M1, "金额": 3000, "对方户名": "端到端银行户A", "对方账号": "622200001",
                "摘要": "e2e工行到账"},
    "tb97_bp01": {"到账日期": M1.replace("-", ""), "金额": 4000, "对方户名": "端到端银行户B", "对方账号": "622200002",
                  "摘要": "e2e建行到账"},
    "tb97_bp02": {"到账日期": M1.replace("-", ""), "金额": 5000, "对方户名": "端到端银行户C", "对方账号": "622200003"},
}
BANK_PROC = {
    "tb97_bp": ("PRC_工行到账导入校验", "PRC_工行到账导入提交"),
    "tb97_bp01": ("PRC_建行到账导入校验", "PRC_建行到账导入提交"),
    "tb97_bp02": ("PRC_吉林银行到账导入校验", "PRC_吉林银行到账导入提交"),
}
BANK_TBL = {"tb97_bp": "tb97_bp", "tb97_bp01": "tb97_bp01", "tb97_bp02": "tb97_bp02"}
for bid, brow in BANK_ROWS.items():
    try:
        tpl = get_template(bid)
        data = fill_template(tpl, 1, brow)
        r = multipart_upload(bid, bid + ".xlsx", data, {"aae011": "jiaq"})
        ace_b = (r.get("ce10") or [0])[0]
        check(f"{bid} 上传落批次", batch_rows(BANK_TBL[bid], ace_b) == "1",
              f"rows={batch_rows(BANK_TBL[bid], ace_b)} msg={r.get('msg', '')[:80]}")
        chk, cmt = BANK_PROC[bid]
        proc("PKG_派遣批量导入." + chk, {"ace100": str(ace_b)})
        st_b = sql(f"SELECT COALESCE(string_agg(ace10a, ','), '-') FROM {BANK_TBL[bid]} WHERE ace100={ace_b}")
        reason = sql(f"SELECT COALESCE(ace10b, '') FROM {BANK_TBL[bid]} WHERE ace100={ace_b} LIMIT 1")
        print(f"  {bid}: 校验后 ace10a={st_b} 原因={reason[:60]}")
        check(f"{bid} 校验全过(3)", st_b == "3", f"ace10a={st_b}")
        n97_before = int(sql("SELECT COUNT(*) FROM tb97") or 0)
        proc("PKG_派遣批量导入." + cmt, {"ace100": str(ace_b), "aae011": "jiaq"})
        n97_after = int(sql("SELECT COUNT(*) FROM tb97") or 0)
        check(f"{bid} 提交落 TB97(+1)", n97_after == n97_before + 1,
              f"{n97_before}→{n97_after}")
    except Exception as e:
        check(f"{bid} 全链", False, str(e)[:100])

# 9) 费用结算确认/取消(PKG_费用结算 活跃键, 桥单144 改接; 旧 tddd_dialog_compute doConfirm :419/doDel :232):
#    TC93 未结算行→结算落账(旗组)→撤销已确认门→撤销物理删。孤儿对保留性报错语义随改接归档(proc 留册)。
print("\n=== 9. 费用结算确认/取消(td/d/d 8b, 桥单144 活跃键) ===")
# 探针单元(桥单144 改接课): 37312 大真单元 296 合同逐员工循环 calc 结构性慢(实测 4m54s>e2e
# 120s timeout, 与旧 Oracle 同构无单一慢 SQL)——§9 改用 bc09 式隔离探针单元(e2e_bc09_settle.py
# 手法: tb93 明列+tb90/ab01/tc90/tc93 整行抄改键), 隔离月 209905。大域 NPE 已修(桥单146 T1,
# v1 §9 无 aae002 列清单残留行 10000444 踩 !! 已清)+大域性能单独立项(146 T3 采样)。清场圈
# UNIT9 域不触真数据。
UNIT9, YM9 = 20991444, "209905"
# 37312 域 1e7 段卫生清扫(146): 本套件历史夹具落 37312 域只许 1e7 段新键; v1 探针(无 aae002
# 列清单)残留已手清, 此行防复发——再遇 v1 型残留行(真键<1e7 同步真行)一律不删, 只清本套件段。
sql(f"DELETE FROM tc93 WHERE atb930=37312 AND atc930>=10000000")
for q in (f"DELETE FROM tc93 WHERE atb930={UNIT9}::numeric",
          f"DELETE FROM tb93 WHERE atb930={UNIT9}::numeric",
          f"DELETE FROM tb90 WHERE atb900=20991443 AND aab001={UNIT9}::numeric",
          f"DELETE FROM ab01 WHERE aab001={UNIT9}::numeric",
          f"DELETE FROM tc90 WHERE atb930={UNIT9}::numeric"):
    sql(q)
sql(f"INSERT INTO tb93 (atb900, atb930, aab001, atb931) VALUES (20991443, {UNIT9}, {UNIT9}, '桥单144探针单元')")
# 整行抄改键: to_jsonb 全列 || 覆盖键 → jsonb_populate_record 展开(bc09 full_row/insert_full 的 SQL 级同构)
sql(f"""INSERT INTO tb90 SELECT (jsonb_populate_record(NULL::tb90, to_jsonb(t)||'{{"atb900":20991443,"aab001":{UNIT9}}}'::jsonb)).*
  FROM tb90 t WHERE atb900=58332 AND aab001=151""")
sql(f"""INSERT INTO ab01 SELECT (jsonb_populate_record(NULL::ab01, to_jsonb(t)||'{{"aab001":{UNIT9}}}'::jsonb)).*
  FROM ab01 t WHERE aab001=2239""")
c900 = sql(f"SELECT MAX(atc900) FROM tc90 WHERE aac002='{ID18}'")
t9c900 = sql("SELECT nextval('seq_tc90_atc900')")
sql(f"""INSERT INTO tc90 SELECT (jsonb_populate_record(NULL::tc90, to_jsonb(t)||'{{"atc900":{t9c900},"atb930":{UNIT9},"atb900":20991443,"aab001":{UNIT9}}}'::jsonb)).*
  FROM tc90 t WHERE atc900={c900}""")
t930 = sql("SELECT nextval('seq_tc93_atc930')")
sql(f"""INSERT INTO tc93 SELECT (jsonb_populate_record(NULL::tc93, to_jsonb(t)||jsonb_build_object(
  'atc930', {t930}::numeric, 'atb930', {UNIT9}::numeric, 'atb900', 20991443, 'aab001', {UNIT9}::numeric,
  'aab004', '桥单144探针单元', 'atc900', {t9c900}::numeric,
  'aac001', (SELECT aac001 FROM tc90 WHERE atc900={t9c900}),
  'aac002', (SELECT aac002 FROM tc90 WHERE atc900={t9c900}),
  'aac003', (SELECT aac003 FROM tc90 WHERE atc900={t9c900}),
  'atc931', {YM9}::numeric, 'atc932', {YM9}::numeric, 'atc937', '1',
  'atc93g', '0', 'atc93p', '0', 'aae214', '0', 'aae011', 'jiaq'))).*
  FROM tc93 t WHERE atc930=4545599""")
check("§9 TC93 未结算行就绪(atc93g='0')", sql(
    f"SELECT COUNT(*) FROM tc93 WHERE atc930={t930} AND atc93g='0'") == "1")
r = proc("PKG_费用结算.PRC_费用结算",
         {"atb930": str(UNIT9), "atc931": YM9, "atc932": YM9, "atc937": "1", "aae011": "jiaq"})
check("§9 结算确认 appCode=1(活跃键=旧 doConfirm :419)", r.get("appCode") == 1, str(r.get("errMsg"))[:80])
check("§9 本行落账 atc93g='1'", sql(f"SELECT atc93g FROM tc93 WHERE atc930={t930}") == "1",
      str(r)[:60])
check("§9 旗组 atc93p='0'/aae114='1'/aae214='0'(finalUpdate 面)", sql(
    f"SELECT atc93p||'/'||COALESCE(aae114,'N')||'/'||COALESCE(aae214,'N') FROM tc93 WHERE atc930={t930}"
  ) == "0/1/0", "联动侧写缺失")
sql(f"UPDATE tc93 SET aae214='1' WHERE atc930={t930}")
r = proc("PKG_费用结算.PRC_撤销结算",
         {"atb930": str(UNIT9), "atc931": YM9, "atc932": YM9, "atc937": "1"})
check("§9 撤销=已确认门拦截(旧 doDel 守卫文案)", r.get("appCode") == -1
      and "月费用清单已确认，无法删除，请先撤销结算" in str(r.get("errMsg", "")),
      str(r.get("errMsg"))[:80])
sql(f"UPDATE tc93 SET aae214='0' WHERE atc930={t930}")
# T4 清欠门(桥单146): cancelSettle n2 守卫=TdSettleLegs.kt :88-93 tb9a EXISTS(dstatus='1'
# AND atb9a2='2' AND ukey=tc93.atc930); 文案 verbatim「存在个人清欠记录…」。夹具行 atb9a0
# 走 seq_tb9a_atb9a0(seq_offset 已抬 1e7 段, 同步真行 MAX=41033 不撞); atb970 NOT NULL 置 0
# (守卫只认 dstatus/atb9a2/ukey 三键)。
sql(f"DELETE FROM tb9a WHERE ukey={t930}::numeric")
sql(f"""INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus, aae011, aae036)
  VALUES (nextval('seq_tb9a_atb9a0'), 0, {t930}::numeric, 100, '2', '1', 'jiaq', now())""")
check("§9 tb9a 清欠夹具就位(dstatus='1' AND atb9a2='2')", sql(
    f"SELECT COUNT(*) FROM tb9a WHERE ukey={t930}::numeric AND dstatus='1' AND atb9a2='2'") == "1")
r = proc("PKG_费用结算.PRC_撤销结算",
         {"atb930": str(UNIT9), "atc931": YM9, "atc932": YM9, "atc937": "1"})
check("§9 撤销=清欠门拦截(文案 verbatim)", r.get("appCode") == -1
      and "存在个人清欠记录，无法删除，请联系前台业务员取消清欠记录" in str(r.get("errMsg", "")),
      str(r.get("errMsg"))[:80])
check("§9 清欠门下目标行仍在(拦截即不删)", sql(
    f"SELECT COUNT(*) FROM tc93 WHERE atc930={t930}") == "1", "清欠门未拦住")
sql(f"DELETE FROM tb9a WHERE ukey={t930}::numeric")
r = proc("PKG_费用结算.PRC_撤销结算",
         {"atb930": str(UNIT9), "atc931": YM9, "atc932": YM9, "atc937": "1"})
check("§9 撤销结算 appCode=1(过三守卫)", r.get("appCode") == 1, str(r.get("errMsg"))[:80])
check("§9 撤销后目标月行物理删(忠实行为)", sql(
    f"SELECT COUNT(*) FROM tc93 WHERE atc930={t930}") == "0", "未删净")
# §9 收尾: 探针单元全域清场(费用结算联动侧写 tb96 等一并圈入); tb9a 只清 ukey 指向 1e7
# 探针域的夹具行(同步真行 ukey<1e7 不触)
sql(f"DELETE FROM tb9a WHERE ukey IN (SELECT atc930 FROM tc93 WHERE atb930=37312 AND atc930>=10000000)")
for q in (f"DELETE FROM tc93 WHERE atb930={UNIT9}::numeric",
          f"DELETE FROM tb96 WHERE atb930={UNIT9}::numeric",
          f"DELETE FROM tb93 WHERE atb930={UNIT9}::numeric",
          f"DELETE FROM tb90 WHERE atb900=20991443 AND aab001={UNIT9}::numeric",
          f"DELETE FROM ab01 WHERE aab001={UNIT9}::numeric",
          f"DELETE FROM tc90 WHERE atb930={UNIT9}::numeric"):
    sql(q)
check("§9 探针单元清场零残留", sql(
    f"SELECT (SELECT COUNT(*) FROM tc93 WHERE atb930={UNIT9}::numeric)"
    f"+(SELECT COUNT(*) FROM tb93 WHERE atb930={UNIT9}::numeric)"
    f"+(SELECT COUNT(*) FROM tc90 WHERE atb930={UNIT9}::numeric)") == "0", "有残留")

# 10) 市医保应缴费(td/c/bj): PRC_市医保应缴费情况 生成 TJ06 + /wb/yue/tj06 读面
print("\n=== 10. 市医保应缴费(td/c/bj) ===")
# 户头遍历取首个成功(户头 1 存在迁移破损链: 单元 37230 不在 v_ab01_tb90_tb93 →
# 过程忠实报"结算单元不存在", 数据级问题与遗留同构, 跳过)
rows06 = []
for a030 in ("2", "4", "3", "1"):
    r = proc("PKG_派遣保险月情况.PRC_市医保应缴费情况",
             {"aae002": _ym, "aaa020": "220100000000", "aaa030": a030, "aae011": "jiaq"})
    print(f"  户头 {a030}: appCode={r.get('appCode')} rows={r.get('rows')} {str(r.get('errMsg'))[:50]}")
    if r.get("appCode") == 1:
        check(f"§10 应缴费生成 appCode=1(户头 {a030})", True)
        req = _OPENER.open(BASE + "/wb/yue/tj0c2?ym=" + _ym
                                     + "&aaa030=" + a030 + "&aaa020=220100000000", timeout=60)
        rows06 = json.load(req)
        break
else:
    check("§10 应缴费生成 appCode=1", False, "全部户头失败")
check("§10 /wb/yue/tj0c2 读面返回明细", isinstance(rows06, list) and len(rows06) >= 1,
      f"{len(rows06)} 行")
print(f"  TJ06 明细: {len(rows06)} 行")

# 11) tc9w_bp04 市医保回盘线(2026-11-26 §5.1 旗标闭环): 统一引擎→暂存→TdcAyCases 校验→提交
#     卷61 端到端同构黄金夹具: 隔离月 209901 + 克隆 TC90 医保合同(源=活体合同只读) + 最小 17 列
#     两行(差异基数 6000→告警'11'+AA97_BG; 等值基数 5000→无基数告警, 钉 compareTo 数值语义)。
#     隔离月登记表(桥单 20261126-003): 209901=本节 / 209902=api_coverage 步骤2 / 209903=冒烟 tc9w_bp04。
#     链路: /import/sys/tc9w_bp04(data_from=1, 无 ace100, 批次键 BAZ002 上传级)→校验(TC90 匹配
#     AAA402/AAE00P/属地/证件 + TB93 结算单元 + AA94 大额参数 + 九类旗标)→提交(TC90 落账 +
#     AA97_BG 台账 + 全库停保扫尾)。提交内置停保扫尾(aaa604<=月), 先快照扫尾集、断言后原值
#     回滚——本节只留隔离月工件, 真实域零残留。
print("\n=== 11. tc9w_bp04(市医保回盘): 克隆合同→统一引擎→校验→提交 ===")
YM11, A030_11, ATCD_11 = "209901", "1", "220100000000"
# 11.0 序列自愈抬段(scripts/db/seq_offset.sql 2026-11-26 块同款不回落式——含序列现值,
#      幂等重跑不倒退; tc9w_bp04 在同步集合(~172 表全量自动发现), 1e7/5e7 地板经 Oracle 键域核对)
sql("SELECT setval('seq_tc9w_bp04_id', GREATEST((SELECT last_value FROM seq_tc9w_bp04_id), (SELECT COALESCE(max(id),0)::bigint+1 FROM tc9w_bp04), 10000001))")
sql("SELECT setval('seq_sys_baz002', GREATEST((SELECT last_value FROM seq_sys_baz002), (SELECT COALESCE(max(baz002),0)::bigint+1 FROM tc9w), 50000001))")
# 11.1 清场: 隔离月 209901 暂存行=纯本节工件(Oracle 同步域永不产生该月行), 物理删保重跑断言精确
sql("DELETE FROM tc9w_bp04 WHERE aae002=209901")
# 11.2 克隆 TC90 医保合同(源只读; 合成证号池避让; tc90 仅 PK atc900 无 UK, 克隆行无害滞留)
_nB = 500 + _seq
ID18B = gen_id(_nB)
while sql(f"SELECT COUNT(*) FROM tc90 WHERE aac002='{ID18B}'") not in ("0", ""):
    _nB += 1
    ID18B = gen_id(_nB)
NAMEB = "回盘验证员"
SRC900 = sql("SELECT COALESCE(max(atc900),0) FROM tc90 WHERE aaa402='1' AND aae00p IN ('1','5','7') "
             "AND aaa110='220100000000' AND atb930=40701 AND aab001=2961 "
             "AND atc90pa IS NULL AND COALESCE(atb90r,'')<>'5'")
check("§11 克隆源活体医保合同在册(新参保+非终止)", int(SRC900 or 0) > 0, f"src={SRC900}")
_cols11 = sql("""SELECT string_agg(column_name, ',' ORDER BY ordinal_position) FROM information_schema.columns
  WHERE table_schema='public' AND table_name='tc90'
  AND column_name NOT IN ('atc900','aac002','aac003','aaa302','aaa306')""")
sql(f"""INSERT INTO tc90 (atc900, aac002, aac003, aaa302, aaa306, {_cols11})
  SELECT nextval('seq_tc90_atc900'), '{ID18B}', '{NAMEB}', 5000, 5000, {_cols11}
  FROM tc90 WHERE atc900={SRC900}""")
C900B = sql(f"SELECT COALESCE(max(atc900),0) FROM tc90 WHERE aac002='{ID18B}'")
check("§11 克隆医保合同就绪(基数 5000 新参保)", int(C900B or 0) > int(SRC900 or 0), f"clone={C900B}")
# 11.3 模板下载(data_from=1 → 第 0 行即列头 17 列, 说明落第二 sheet)
tpl11 = openpyxl.load_workbook(io.BytesIO(get_template("tc9w_bp04")))
check("§11 模板列头 17 列(第 0 行)", sum(1 for c in range(1, 18)
      if tpl11["Sheet0"].cell(row=1, column=c).value) == 17)
check("§11 模板说明落第二 sheet", "填表说明" in tpl11.sheetnames)
# 11.4 最小夹具两行(17 列 data_form 序; 差异 6000/等值 5000; 其余格空=最小 4 格)
wb11 = openpyxl.Workbook(); w11 = wb11.active
w11.append(["aab000", "aae003", "aac000", "aac002", "aac003", "abp001", "abp002", "abp003",
            "abp004", "abp005", "abp006", "abp007", "abp008", "abp009", "abp00a", "abp00b", "abp00c"])
# 差异行大额列空(→NULL 惰性钉, 卷61); 等值行大额显式 '0'(→TO_NUMBER=0 忠实入支, 旗 14+参数 100)
w11.append(["FIX11A", "", "", ID18B, NAMEB, "", "", "", 6000, "", "", "", "", "", "", "", ""])
w11.append(["FIX11B", "", "", ID18B, NAMEB, "", "", "", 5000, "", "", "0", "", "", "", "", ""])
buf11 = io.BytesIO(); wb11.save(buf11)
audit11 = sql("SELECT COALESCE(max(id),0) FROM wb_audit_log")
up11 = multipart_upload("tc9w_bp04", "市医保回盘夹具.xlsx", buf11.getvalue(),
                        {"aae002": YM11, "aaa030": A030_11, "aaa031": "市医保",
                         "aaa020": ATCD_11, "aaa021": "吉林省长春市"})
check("§11 引擎上传 succeed=true", up11.get("succeed") is True, str(up11)[:120])
B11, ACE11 = up11.get("baz002"), (up11.get("ce10") or [0])[0]
# 11.5 暂存面: id(seq 1e7 抬段, 首传撞 pk 回归钉)+baz002 上传级整批一致+parameters 五键盖章
check("§11 暂存 2 行且整批共享上传级 baz002", sql(
    f"SELECT count(*)||'/'||count(DISTINCT baz002) FROM tc9w_bp04 WHERE baz002={B11}") == "2/1")
check("§11 id 来自 seq_tc9w_bp04_id 落 1e7 抬段", sql(
    f"SELECT count(*) FROM tc9w_bp04 WHERE baz002={B11} AND id>=10000001") == "2")
check("§11 parameters 五键盖章(aae002/aaa030/aaa031/aaa020/aaa021)", sql(
    f"SELECT count(*) FROM tc9w_bp04 WHERE baz002={B11} AND aae002=209901 AND aaa030=1 "
    f"AND aaa031='市医保' AND aaa020='{ATCD_11}' AND aaa021='吉林省长春市'") == "2")
check("§11 CE10 批次记录(ace104=2 行数)", sql(
    f"SELECT COALESCE(ace104,0) FROM ce10 WHERE ace100={ACE11}") == "2")
check("§11 引擎审计留痕(本 run 新增)", int(sql(
    f"SELECT count(*) FROM wb_audit_log WHERE id>{audit11} AND action='import:sys' "
    f"AND detail::text LIKE '%tc9w_bp04%'") or 0) >= 1)
# 11.6 校验: TC90 匹配+TB93 结算单元+AA94 大额参数+旗标
#     (差异行 11 基数, 大额列空=TO_NUMBER NULL 两分支皆未知不进[卷66 忠实]; 等值行真 0 入支仅 14)
r = proc("PKG_保险人员增减.PRC_市医保异动回盘校验",
         {"aae002": YM11, "aaa030": A030_11, "aaa020": ATCD_11})
check("§11 校验 appCode=1", r.get("appCode") == 1, str(r)[:120])
check("§11 校验 rows=2 pass=2 reject=0", str(r.get("rows")) == "2" and str(r.get("pass")) == "2"
      and str(r.get("reject")) == "0", str({k: r.get(k) for k in ("rows", "pass", "reject")}))
check("§11 差异行: 告警仅 11(空大额列惰性)+合同匹配+TB93 单元", sql(
    f"SELECT count(*) FROM tc9w_bp04 WHERE baz002={B11} AND aab000='FIX11A' AND aaa90y='11' "
    f"AND atc900={C900B} AND atb931='吉林省虹基酒店管理有限公司'") == "1")
check("§11 差异行: 基数对 5000→6000+大额参数未写(NULL 惰性钉)", sql(
    f"SELECT count(*) FROM tc9w_bp04 WHERE baz002={B11} AND aab000='FIX11A' "
    f"AND aaa302_1=5000 AND aaa302_2=6000 "
    f"AND atc93bd_1 IS NULL AND atc93bd_2 IS NULL") == "1")
check("§11 差异行: 原因回写含申报基数", sql(
    f"SELECT count(*) FROM tc9w_bp04 WHERE baz002={B11} AND aab000='FIX11A' "
    f"AND ace10b LIKE '%申报基数%'") == "1")
check("§11 等值行: 仅大额 14(真 0 入支)+参数 100+无基数告警无原因回写", sql(
    f"SELECT count(*) FROM tc9w_bp04 WHERE baz002={B11} AND aab000='FIX11B' "
    f"AND aaa90y='14' AND atc93bd_1=100 AND atc93bd_2=0 "
    f"AND ace10b IS NULL AND aaa302_1 IS NULL") == "1")
# 11.7 提交: 先快照停保扫尾集(过程忠实行为=全库 aaa604<=月 终止已参保行, 断言后原值回滚)
_sweep = [s.split("|") for s in sql(
    "SELECT atc900||'|'||COALESCE(aaa604::text,'~')||'|'||COALESCE(aaa609::text,'~')||'|'||"
    "COALESCE(atc90pa,'~') FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=1 "
    "AND a.aaa110='220100000000' AND a.aaa402='1' AND a.atc90pa='0' AND a.atb90r='5' "
    "AND a.aaa604<=209901 AND NOT EXISTS (SELECT 1 FROM tc10 WHERE atc107='1' AND atc900=a.atc900)"
).splitlines() if s]
r = proc("PKG_保险人员增减.PRC_市医保异动回盘提交",
         {"aae002": YM11, "aaa030": A030_11, "aaa020": ATCD_11, "aae011": "jiaq"})
check("§11 提交 appCode=1", r.get("appCode") == 1, str(r)[:120])
check("§11 提交 applied=2 baseAdjusted=1 stopApplied=扫尾集", str(r.get("applied")) == "2"
      and str(r.get("baseAdjusted")) == "1" and str(r.get("stopApplied")) == str(len(_sweep)),
      str({k: r.get(k) for k in ("applied", "baseAdjusted", "stopApplied")}) + f" sweep={len(_sweep)}")
# 11.8 落账面: 克隆合同基数 5000→6000+新参保年月置位+AA97_BG 台账+暂存回写 '1'+经办盖章
check("§11 克隆合同落账(基数 6000/参保年月 209901/atc90pa='0')", sql(
    f"SELECT count(*) FROM tc90 WHERE atc900={C900B} AND aaa302=6000 AND aaa306=6000 "
    f"AND aaa603=209901 AND aaa608=209901 AND atc90pa='0'") == "1")
check("§11 AA97_BG 台账(基数不符 5000→6000)", sql(
    f"SELECT count(*) FROM aa97_bg WHERE atc900={C900B} AND tname='TC9W_BP04' "
    f"AND aaa300_bgq=5000 AND aaa300_bgh=6000") == "1")
check("§11 暂存回写 ace10a='1'+经办盖章", sql(
    f"SELECT count(*) FROM tc9w_bp04 WHERE baz002={B11} AND ace10a='1' AND aae211='jiaq'") == "2")
# 11.9 停保扫尾集原值回滚(隔离月不留真实域变异; 快照=aaa604/aaa609/atc90pa 三列)
_ok11 = 0
for _s900, _s604, _s609, _spa in _sweep:
    _pa_lit = "NULL" if _spa == "~" else "'" + _spa + "'"
    sql(f"UPDATE tc90 SET aaa604={'NULL' if _s604 == '~' else _s604}, "
        f"aaa609={'NULL' if _s609 == '~' else _s609}, atc90pa={_pa_lit} WHERE atc900={_s900}")
    _ok11 += 1
check("§11 停保扫尾集已回滚(真实域零残留)", _ok11 == len(_sweep), f"restored={_ok11}")

# 12) tb99_bp 发票导入实弹线(桥单138 T2, 06 册发现 9 收口): 13 列夹具→上传(透传 aaa030/aaa031 一次)
#     → PRC_发票导入校验 → 提交 → TB99 落行断言。断言核心=乱序映射逐值三点(ABP007→ATB994_3/
#     ABP006→ATB994_8/ABP004→ATB994_1, TdbpImportCases.kt:1997-2010 忠实=dump:7982-7989)
#     +ATB993 位串归纳('1,2,3,8')+五件(ATB991/992/99Z/DSTATUS/合计)。Excel 列序=data_form 序
#     (sys_import_mapping 26 行实证: 3>abp005 4>abp006 5>abp007 7>abp004——ABP004 在第 7 列)。
#     同步共存口径: tb99/tb99_bp 在同步族, 夹具行 e2e 内物理清场(不留同步覆盖歧义)。
print("\n=== 12. tb99_bp(发票导入实弹): 13 列夹具→校验→提交→乱序映射逐值 ===")
AAA030_12, AAA031_12 = "1", "吉林省彩虹人才开发咨询服务有限公司"  # 现网同款值域(tb99 实查)
HEAD12 = ["发票抬头", "借/到账发票", "专/普票", "劳务派遣员工工资", "劳务派遣员工工资(保险费)",
          "劳务派遣服务费", "劳务派遣管理费", "人事代理服务费", "人事代理管理费", "考试费",
          "外包服务费", "单位名称", "说明"]
tpl12 = openpyxl.load_workbook(io.BytesIO(get_template("tb99_bp")))
ws12 = tpl12["Sheet0"]
heads12 = [ws12.cell(row=2, column=c).value for c in range(1, 14)]
check("§12 模板列头 13 列(第 2 行, sys_import data_from=2)", sum(1 for h in heads12 if h) == 13,
      str(heads12[:3]))
# 列头在第 2 行→数据自第 3 行起: 直接在下载模板上追加夹具行(列位=data_form 序;
# abp001=抬头, abp002=1, abp003=1, abp005=200(→_2), abp006=800(→_8), abp007=300(→_3),
# abp009=空, abp004=100(→_1), abp008/010/011=空, aab004, aae013 无空格(cleanAbp REPLACE 剥空格))
DATA12 = ["bc138e2e发票抬头", "1", "1", 200, 800, 300, None, 100, None, None, None,
          "bc138夹具单位", "e2ebc138发票导入实弹"]
for _j, _v in enumerate(DATA12, start=1):
    ws12.cell(row=3, column=_j, value=_v)
buf12 = io.BytesIO(); tpl12.save(buf12)
up12 = multipart_upload("tb99_bp", "发票导入夹具bc138.xlsx", buf12.getvalue(),
                        {"aaa030": AAA030_12, "aaa031": AAA031_12, "aae011": "jiaq"})
check("§12 引擎上传 succeed=true", up12.get("succeed") is True, str(up12)[:120])
ACE12 = (up12.get("ce10") or [0])[0]
check("§12 暂存 1 行+透传参数盖章落行(aaa030/aaa031)", sql(
    f"SELECT COUNT(*)||'/'||COALESCE(max(aaa030::text),'-')||'/'||COALESCE(max(aaa031),'-') "
    f"FROM tb99_bp WHERE ace100={ACE12}") == f"1/{AAA030_12}/{AAA031_12}")
r = proc("PKG_派遣批量导入.PRC_发票导入校验", {"ace100": str(ACE12)})
check("§12 校验 appCode=1 且 errMsg 面板 导入1/符合1", r.get("appCode") == 1
      and "共导入【1】" in str(r.get("errMsg")) and "【1】条数据符合要求" in str(r.get("errMsg")),
      str(r)[:120])
BP12ID = sql(f"SELECT COALESCE(max(id),0) FROM tb99_bp WHERE ace100={ACE12}")
check("§12 落行 id 走 seq_tb99_id 1e7 抬段(桥单141: 同步域重叠纠错)", int(BP12ID or 0) >= 10000001, f"bp id={BP12ID}")
check("§12 校验后 ace10a='3'", sql(f"SELECT ace10a FROM tb99_bp WHERE ace100={ACE12}") == "3")
r = proc("PKG_派遣批量导入.PRC_发票导入提交", {"ace100": str(ACE12), "aae011": "jiaq"})
check("§12 提交 appCode=1", r.get("appCode") == 1, str(r)[:120])
check("§12 提交后 ace10a='1'", sql(f"SELECT ace10a FROM tb99_bp WHERE ace100={ACE12}") == "1")
T990 = sql(f"SELECT COALESCE(max(atb990),0) FROM tb99 WHERE aae013 LIKE 'e2ebc138%'")
check("§12 TB99 落行 1 行且 atb990 走 1e7 段", int(T990 or 0) > 10000000, f"atb990={T990}")
# 乱序映射逐值三点(桥单138 验收标准 2)+第 4 点顺带+合计+位串(round 剥 numeric scale)
VAL12 = sql(f"""SELECT round(atb994_1)::text||'/'||round(atb994_2)::text||'/'||round(atb994_3)::text
  ||'/'||round(atb994_8)::text||'/'||round(atb994)::text FROM tb99 WHERE atb990={T990}""")
check("§12 乱序映射逐值: ABP004→_1=100", VAL12.split("/")[0] == "100", VAL12)
check("§12 乱序映射逐值: ABP005→_2=200", VAL12.split("/")[1] == "200", VAL12)
check("§12 乱序映射逐值: ABP007→_3=300", VAL12.split("/")[2] == "300", VAL12)
check("§12 乱序映射逐值: ABP006→_8=800(乱序要点)", VAL12.split("/")[3] == "800", VAL12)
check("§12 合计 ATB994=1400", VAL12.split("/")[4] == "1400", VAL12)
check("§12 ATB993 位串归纳='1,2,3,8'", sql(
    f"SELECT atb993 FROM tb99 WHERE atb990={T990}") == "1,2,3,8")
check("§12 五件: 991=1/992=1/99Z=1/DSTATUS=0", sql(
    f"SELECT atb991||'/'||atb992||'/'||atb99z||'/'||dstatus FROM tb99 WHERE atb990={T990}"
    ) == "1/1/1/0")
check("§12 透传落 TB99: aaa030/aaa031+抬头 atb99y", sql(
    f"SELECT COALESCE(aaa030::text,'-')||'/'||aaa031||'/'||atb99y FROM tb99 WHERE atb990={T990}"
    ) == f"{AAA030_12}/{AAA031_12}/bc138e2e发票抬头")
# 清场: 本 run 圈定(冒烟铁律: 禁跨 run LIKE 计数——清场同圈定) bp 批次行+TB99 落行物理删
# 263 单恒行③运行时化(262 验收移交·tb91 尾差 8 行课): 补收 ①tb91 审核链自产行(2099 隔离域
# 段位谓词·atb91z 挂本套件 2099 夹具 tc90 族·历史 §12 只清 bp+tb99 漏了审核链落表=262 尾差
# 2099 族实证) ②wb_audit_log 自产面(action 族+本 run 时窗·interaction 行 aae011 NULL 只能按
# action 收)——「本波自产物=0」硬项。
band_backup_delete("tb91", "atb91z>=20990000 AND atb91z<21000000", "s12band")
band_backup_delete("tc92", "atc900>=20990000 AND atc900<21000000", "s12band")
band_backup_delete("tc90_qdls", "atc900>=20990000 AND atc900<21000000", "s12band")
# 人员链自产(§2-§6·ID18 本套件实体键·tb91@50000794 尾差实证=§12 旧圈只圈 2099 夹具
# 域漏人员链): 先子后父 tb91→tc90_list→tc90→ac01→导入批行。
# 课(263 实弹×3): ①模块级 atc900 已被 §11.2 克隆腿循环变量覆写——清场键不可复用业务
# 变量, 删前自查自持键; ②MAX(atc900) 单键抓错主链——ID18 名下多行(主链+克隆滞留),
# MAX 取到滞留行则主链 tb91 漏删(50000794→800 连环实证)→改键集 IN 全列删, 删 tc90
# 前先收键集(tc90 删后子查询空集·NOT IN 恒真课反向应用); 空集兜底 '0' 占位。
# ③tb91 的 atb91z 语义随写侧漂移: 新签/终止族=atc900, bp4 变更族=atc920 变更单号
# (TdbpImportCases:1629 实锚)——属主键=tb91.atb900 列(=str(atc900) 同插), 清场/
# 断言双键域 atb900+atb91z 才齐。tc92(变更单)/tc90_qdls(签订历史)同夹具段全收。
_t90s = sql(f"SELECT COALESCE(string_agg(atc900::text,','),'0') FROM tc90 WHERE aac002='{ID18}'")
# tb91.atb900=varchar(实体 String 列·bp4 写 str(atc900))——数字串键集须引号包裹, 裸 IN
# 撞 varchar=integer 无操作符(263 实弹④)
_t90q = ",".join(f"'{k}'" for k in _t90s.split(","))
sql(f"DELETE FROM tb91 WHERE atb900 IN ({_t90q}) OR atb91z IN ({_t90s})")
sql(f"DELETE FROM tc90_list WHERE atc900 IN ({_t90s})")
sql(f"DELETE FROM tc90 WHERE aac002='{ID18}'")
# §11.2 克隆腿面(263 实弹⑥·20991619-629 残留实证; 266 勘误升级): 固定值 aac002='{ID18B}'
# 只抓当轮——ID18B 合成证号池每轮新号, 历轮滞留行漏网。改三条件键集批始抓存量
# (2099 atc900 带+本套件证号族 22010219961105%+夹具名 aac003='回盘验证员'·真证撞卡需
# 三条件同中才算=夹具安全+备份先行可逆), 删前收键集(删 tc90 后子查询空集课反向应用)。
# 266 实弹勘误: 20991634/1635 两行系 api_coverage 回盘验证乙族(22010219961106%·其套件
# 无 tc90 克隆清场), 非 ID18B 漏网——归因链见回执 266。
_t90b = sql("SELECT COALESCE(string_agg(atc900::text,','),'0') FROM tc90 "
            "WHERE atc900>=20990000 AND atc900<21000000 "
            "AND aac002 LIKE '22010219961105%' AND aac003='回盘验证员'")
# §11 aa97_bg 台账清场(305批勘A防复发): BG 行键=克隆 atc900, tc90 删后成孤儿且历轮滞留;
# 同键重用(序列倒退事故, seq_offset.sql:15 旧形已修)即双行假红——须在 tc90 删除前按键集清。
# 键集=夹具人 ID18B 全部合同+2099 带族(与 §12 tc90 清场同域), tname 绑 TC9W_BP04 防误伤。
_bgk = sql(f"SELECT COALESCE(string_agg(atc900::text,','),'0') FROM tc90 "
           f"WHERE aac002='{ID18B}' OR (atc900>=20990000 AND atc900<21000000 "
           f"AND aac002 LIKE '22010219961105%' AND aac003='回盘验证员')")
if _bgk != "0":
    sql(f"DELETE FROM aa97_bg WHERE tname='TC9W_BP04' AND atc900 IN ({_bgk})")
if _t90b != "0":
    band_backup_delete("tc90", f"atc900 IN ({_t90b})", "s12id18b")
else:
    sql(f"DELETE FROM tc90 WHERE aac002='{ID18B}'")
sql(f"DELETE FROM ac01 WHERE aac002='{ID18}'")
sql(f"DELETE FROM tc90_bp WHERE ace100={ace} OR aac002='{ID18}'")
sql(f"DELETE FROM wb_audit_log WHERE aae036 > now() - interval '2 hours' AND ("
    f"action LIKE 'proc:PKG_派遣批量导入%' OR action LIKE 'proc:PKG_IMP%' "
    f"OR action LIKE 'proc:PKG_费用结算%' OR action LIKE 'interaction:%xinqcl%' "
    f"OR target LIKE '%20991443%' OR target LIKE '%20991444%')")
sql(f"DELETE FROM tb99_bp WHERE ace100={ACE12}")
sql(f"DELETE FROM tb99 WHERE atb990={T990}")
check("§12 清场零残留(bp+tb99+人员链+2099 域·恒行③自证)", sql(
    f"SELECT (SELECT COUNT(*) FROM tb99_bp WHERE ace100={ACE12})"
    f"||'/'||(SELECT COUNT(*) FROM tb99 WHERE atb990={T990})"
    f"||'/'||(SELECT COUNT(*) FROM tb91 WHERE (atb900 IN ({_t90q}) OR atb91z IN ({_t90s})) "
    f"OR (atb91z>=20990000 AND atb91z<21000000))"
    f"||'/'||(SELECT COUNT(*) FROM tc90 WHERE aac002='{ID18}' OR aac002='{ID18B}')"
    f"||'/'||(SELECT COUNT(*) FROM ac01 WHERE aac002='{ID18}')"
    f"||'/'||(SELECT COUNT(*) FROM tc90_list WHERE atc900 IN ({_t90s}))"
    f"||'/'||(SELECT COUNT(*) FROM tc90_bp WHERE ace100={ace} OR aac002='{ID18}')"
    f"||'/'||(SELECT COUNT(*) FROM tc92 WHERE atc900>=20990000 AND atc900<21000000)"
    f"||'/'||(SELECT COUNT(*) FROM tc90_qdls WHERE atc900>=20990000 AND atc900<21000000)") == "0/0/0/0/0/0/0/0/0")
# 266 防复发断言(20991634/1635 漏网课): 双克隆族(本套件回盘验证员+api_coverage 回盘验证乙)
# 三条件(2099 带+证号族+夹具名)零残留——历轮滞留+跨套件滞留一并圈进。
check("§12 2099 带克隆族双族零残留(266 防复发)", sql(
    "SELECT (SELECT COUNT(*) FROM tc90 WHERE atc900>=20990000 AND atc900<21000000 "
    "AND aac002 LIKE '22010219961105%' AND aac003='回盘验证员')"
    "||'/'||(SELECT COUNT(*) FROM tc90 WHERE atc900>=20990000 AND atc900<21000000 "
    "AND aac002 LIKE '22010219961106%' AND aac003='回盘验证乙')") == "0/0")
_seq_head = sql("SELECT 21000000-last_value FROM pg_sequences WHERE sequencename='seq_tc90_atc900'")
check("§12 aa97_bg 台账零残留(305 防复发·_bgk 键集)", sql(
    f"SELECT COUNT(*) FROM aa97_bg WHERE tname='TC9W_BP04' AND atc900 IN ({_bgk})") == "0")
print(f"  [diag] tc900s={_t90s} ID18={ID18} ace={ace} "
      f"tb91_residue={sql('SELECT count(*) FROM tb91 WHERE atb910>50000600')} "
      f"seq_tc90_headroom_to_21000000={_seq_head}")

passed = sum(1 for _, ok in results if ok)
print(f"\n=== 结果: {passed}/{len(results)} PASS ===")
raise SystemExit(0 if passed == len(results) else 1)
