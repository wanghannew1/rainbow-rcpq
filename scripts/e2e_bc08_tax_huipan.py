#!/usr/bin/env python3
"""e2e_bc08_tax_huipan.py — BC-08 个税回盘族 4 对 8 过程 新旧同判 (桥单 20261130-049)。

对象: PKG_税务接口 回盘方向 — 薪金所得(TC30_BP→TC30) 新个税(TC30_BP04→TC30)
  实际纳税(TC31_BP→TC31, 门=BG<>0 OR ATC311=60000, 门不过=静默不落库行标'1')
  税务员工导入(TC32_BP→AC01造新人+TC32, 2参)。
夹具: 旧侧数据包同款(rainbowpq scripts/replay/tax_huipan_rowdump.py) — 审核态人挂真实单元
  349/37510 + AC01 预置; 隔离键 atc900=20990801/ace100=2099091x; 隔离年月 209901~209903。
判据: 10 项与旧侧 results.json 一致 + 卷40㉝ 错误面补弹(坏证/重名/无基本信息, appCode 仍=1 行上 ACE10B)。
行态: 纪律 v2 全列 dump → work/bc08_tax_huipan_rowdump_new.txt(与旧侧附件逐值对照)。
零残留清场。用法: python3 scripts/e2e_bc08_tax_huipan.py
"""
import json
import os
import subprocess
import sys
import urllib.request
from decimal import Decimal
import decimal

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
NAME, NAME_STF = "重放回盘员", "重放税务员"
ID17, STF_ID17 = "22018319990101996", "22018319990101997"
ATC = 20990801
B_JIN, B_XGS, B_SJ, B_YG = 20990911, 20990912, 20990913, 20990914
ID_JIN, ID_XGS, ID_SJ1, ID_SJ2, ID_STF = 2099091101, 2099091201, 2099091301, 2099091302, 2099091401
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROWDUMP = os.path.join(REPO, "work", "bc08_tax_huipan_rowdump_new.txt")

W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
CK = "10X98765432"

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def id_full(base17):
    s = sum(int(base17[i]) * W[i] for i in range(17))
    return base17 + CK[s % 11]


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    return (r.stdout or "").strip()


def sql_row(q):
    out = sql(f"SELECT row_to_json(t)::text FROM ({q}) t")
    return json.loads(out) if out else None


def norm(v):
    """行态串化等价旧侧 db_full_row 口径: 数值 Decimal 归一(111.00→'111'), 其余 str/None"""
    if v is None:
        return None
    if isinstance(v, (int, float, decimal.Decimal)):
        d = decimal.Decimal(str(v)).normalize()
        return str(d.quantize(1) if d == d.to_integral_value() else d)
    return str(v)


def dump(label, table, where):
    row = sql_row(f"SELECT * FROM {table} WHERE {where}")
    with open(ROWDUMP, "a", encoding="utf-8") as f:
        f.write(f"[{label}] {table}: {json.dumps({k: norm(v) for k, v in row.items()}, ensure_ascii=False)}\n")
    return row


def eqv(expected, got):
    """数值同判(Decimal): 容 PG json 数值化 vs 旧侧串口径"""
    if got is None:
        return expected is None
    try:
        return Decimal(str(expected)) == Decimal(str(got))
    except Exception:
        return False


def proc(name, params):
    from urllib.parse import quote
    req = urllib.request.Request(BASE + "/proc/" + quote(name, safe=""),
                                 data=json.dumps(params).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def clone(table, where, overrides):
    """全行克隆+键改写(等价旧侧 ROWTYPE 造人): SELECT row_to_json → 改键 → 全列 INSERT"""
    row = sql_row(f"SELECT * FROM {table} WHERE {where}")
    assert row, f"克隆源缺失: {table} WHERE {where}"
    row.update(overrides)
    cols, vals = [], []
    for k, v in row.items():
        cols.append(k)
        vals.append("NULL" if v is None else "'" + str(v).replace("'", "''") + "'")
    sql(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({','.join(vals)})")


def main():
    open(ROWDUMP, "w").close()
    id1, id_stf = id_full(ID17), id_full(STF_ID17)
    g1, gstf = "1" if ID17[16] in "13579" else "2", "1" if STF_ID17[16] in "13579" else "2"

    # 预检(残渣=重跑撞行)
    pre = [sql(f"SELECT COUNT(*) FROM {t} WHERE {w}") for t, w in [
        ("tc30_bp", f"ace100 IN ({B_JIN},{B_XGS},{B_SJ},{B_YG})"),
        ("tc30_bp04", f"ace100={B_XGS}"),
        ("tc30", f"aac003 IN ('{NAME}','{NAME_STF}')"),
        ("tc31", f"aac003='{NAME}'"), ("tc31_bp", f"ace100={B_SJ}"),
        ("ac01", f"aac003 IN ('{NAME}','{NAME_STF}')"),
        ("tc32", f"aac003='{NAME_STF}'"), ("tc32_bp", f"ace100={B_YG}"),
        ("tc90", f"atc900={ATC}")]]
    if any(v not in ("0", "") for v in pre):
        rec("PREFLIGHT", False, f"残渣={pre}")
        return

    # 夹具1: 审核态人(克隆源 tc90@14931 → 改键 20990801, 挂真实单元 349/37510, atb90r='3')
    clone("tc90", "atc900=14931", {
        "atc900": ATC, "aac002": id1, "aac003": NAME, "atb90r": "3",
        "atb930": 37510, "atb900": 58530, "aab001": 349,
        "aae002": 209901, "aae003": 209901})
    dump("夹具-TC90审核态", "tc90", f"atc900={ATC}")
    # 夹具2: AC01 行(实际纳税校验按 姓名+身份证 匹配; 员工导入重名核对用)
    sql(f"INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac006, aab299) VALUES ("
        f"nextval('seq_ac01_aac001'), '{id1}', '{NAME}', '{g1}', '1999-01-01', '220100000000')")
    dump("夹具-AC01造入", "ac01", f"aac003='{NAME}'")
    rec("夹具", True, f"人 atc900={ATC} 审核态 + ac01 造入")

    # ── 薪金所得对 ──
    sql(f"INSERT INTO tc30_bp (id, ace100, aac002, aac003, abp003, abp00b, abp00c, abp00d, "
        f"abp00e, abp00f, abp00n, abp00o, abp00q, abp00r, aae011) VALUES ("
        f"{ID_JIN}, {B_JIN}, '{id1}', '{NAME}', '2099-01-15', "
        f"'111','222','333','444','555','60000','888','666','777', 'jiaq')")
    sql(f"INSERT INTO tc30_bp (id, ace100, aac002, aac003, abp003, abp00b, abp00c, abp00d, "
        f"abp00e, abp00f, abp00n, abp00o, abp00q, abp00r, aae011) VALUES ("
        f"2099091199, {B_JIN}, '{id1}', '{NAME}', '2099-99-99', "
        f"'111','222','333','444','555','60000','888','666','777', 'jiaq')")
    r = proc("PKG_税务接口.PRC_薪金所得回盘校验", {"ace100": str(B_JIN)})
    bp = dump("薪金-校验后", "tc30_bp", f"id={ID_JIN}")
    neg = dump("薪金-负行-校验后", "tc30_bp", "id=2099091199")
    ok = (r.get("appCode") == 1 and bp.get("ace10a") == "3"
          and bp.get("atc900") == ATC and bp.get("aae002") == 209901
          and bp.get("aaa030") == 1 and bp.get("aaa031") == "吉林省彩虹人才开发咨询服务有限公司"
          and neg.get("ace10a") == "2" and neg.get("ace10b") == "所得期间起格式不正确|"
          and r.get("pass") == 1 and r.get("reject") == 1)
    rec("薪金-校验", ok,
        f"appCode={r.get('appCode')} 正行={bp.get('ace10a')}(应3) ATC900回填={bp.get('atc900')} "
        f"AAE002={bp.get('aae002')}(应209901) 户头={bp.get('aaa030')}/{bp.get('aaa031')} "
        f"负行={neg.get('ace10a')}/'{neg.get('ace10b')}'(应2/所得期间起格式不正确|) 聚合 pass/reject={r.get('pass')}/{r.get('reject')}")
    r = proc("PKG_税务接口.PRC_薪金所得回盘提交", {"ace100": str(B_JIN)})
    bp = dump("薪金-提交后", "tc30_bp", f"id={ID_JIN}")
    t30 = dump("薪金-TC30产物", "tc30", f"atc900={ATC} AND aae001=209901")
    neg2 = dump("薪金-负行-提交后", "tc30_bp", "id=2099091199")
    ok = (r.get("appCode") == 1 and bp.get("ace10a") == "1" and t30
          and eqv(111, t30.get("atc301")) and eqv(222, t30.get("atc302"))
          and eqv(333, t30.get("atc303")) and eqv(444, t30.get("atc304"))
          and eqv(555, t30.get("atc305")) and eqv(0, t30.get("atc306"))
          and eqv(666, t30.get("atc30h")) and eqv(777, t30.get("atc30i"))
          and t30.get("atb931") == "长春力旺实验初级中学"
          and neg2.get("ace10a") == "2" and neg2.get("ace10b") == "所得期间起格式不正确|")
    rec("薪金-提交", ok,
        f"appCode={r.get('appCode')} ACE10A={bp.get('ace10a')}(应1) TC30 301~306/30H/30I="
        f"{t30.get('atc301')},{t30.get('atc302')},{t30.get('atc303')},{t30.get('atc304')},"
        f"{t30.get('atc305')},{t30.get('atc306')},{t30.get('atc30h')},{t30.get('atc30i')}"
        f"(应111,222,333,444,555,0,666,777)")

    # ── 新个税对 (AAE002=209902 避让薪金行; 夹具自带 AAA030=4101 应被 AB01 户头覆盖) ──
    sql(f"INSERT INTO tc30_bp04 (id, ace100, aae002, aaa030, aaa031, aac002, aac003, "
        f"abp003, abp004, abp00h, abp00i, abp00j, abp00r, abp00u, abp00v, abp00w, abp00x, abp00y, "
        f"atc900, aae011) VALUES ("
        f"{ID_XGS}, {B_XGS}, 209902, 4101, '吉林省重放区', '{id1}', '{NAME}', "
        f"'2099-02-01', '2099-02-28', "
        f"'120000', '60000', '6000', '54000', '6000', '0', '6000', '0', '6000', "
        f"{ATC}, 'jiaq')")
    r = proc("PKG_税务接口.PRC_新个税回盘校验", {"ace100": str(B_XGS)})
    bp = dump("新个税-校验后", "tc30_bp04", f"id={ID_XGS}")
    ok = (r.get("appCode") == 1 and bp.get("ace10a") == "3"
          and bp.get("aae002") == 209902 and bp.get("aaa030") == 1
          and bp.get("aaa031") == "吉林省彩虹人才开发咨询服务有限公司")
    rec("新个税-校验", ok,
        f"appCode={r.get('appCode')} ACE10A={bp.get('ace10a')}(应3) AAE002={bp.get('aae002')}(应209902) "
        f"户头覆盖={bp.get('aaa030')}/{bp.get('aaa031')}")
    r = proc("PKG_税务接口.PRC_新个税回盘提交", {"ace100": str(B_XGS)})
    bp = dump("新个税-提交后", "tc30_bp04", f"id={ID_XGS}")
    t30 = dump("新个税-TC30产物", "tc30", f"atc900={ATC} AND aae001=209902")
    ok = (r.get("appCode") == 1 and bp.get("ace10a") == "1" and t30
          and eqv(120000, t30.get("atc30e")) and eqv(60000, t30.get("atc30f"))
          and eqv(6000, t30.get("atc30g")) and eqv(54000, t30.get("atc307"))
          and eqv(6000, t30.get("atc308")) and eqv(0, t30.get("atc309"))
          and eqv(6000, t30.get("atc30a")) and eqv(0, t30.get("atc30b"))
          and eqv(6000, t30.get("atc30c")))
    rec("新个税-提交", ok,
        f"appCode={r.get('appCode')} ACE10A={bp.get('ace10a')}(应1) TC30 30E/F/G/307~30C="
        f"{t30.get('atc30e')},{t30.get('atc30f')},{t30.get('atc30g')},{t30.get('atc307')},"
        f"{t30.get('atc308')},{t30.get('atc309')},{t30.get('atc30a')},{t30.get('atc30b')},{t30.get('atc30c')}"
        f"(应120000,60000,6000,54000,6000,0,6000,0,6000)")

    # ── 实际纳税对 (双分支: 门过行 ABP00Y=123 / 门不过行 ABP00J=55555+ABP00Y=0) ──
    for rid, j, y in ((ID_SJ1, "6000", "123"), (ID_SJ2, "55555", "0")):
        sql(f"INSERT INTO tc31_bp (id, ace100, aaa030, aaa031, aac002, aac003, abp003, "
            f"abp006, abp00h, abp00i, abp00j, abp00r, abp00u, abp00v, abp00w, abp00x, abp00y, aae011) VALUES ("
            f"{rid}, {B_SJ}, 4101, '吉林省重放区', '{id1}', '{NAME}', '2099-03-15', "
            f"'1', '100000','60000','{j}','54000','6000','0','6000','0','{y}', 'jiaq')")
    r = proc("PKG_税务接口.PRC_实际纳税回盘校验", {"ace100": str(B_SJ)})
    b1 = dump("实际纳税-门过行-校验后", "tc31_bp", f"id={ID_SJ1}")
    b2 = dump("实际纳税-门不过行-校验后", "tc31_bp", f"id={ID_SJ2}")
    ok = (r.get("appCode") == 1 and b1.get("ace10a") == "3" and b2.get("ace10a") == "3"
          and b1.get("aac002") == id1 and b1.get("aae002") == 209903)
    rec("实际纳税-校验", ok,
        f"appCode={r.get('appCode')} 门过行={b1.get('ace10a')} 门不过行={b2.get('ace10a')}(均应3) "
        f"AAC002规范化={b1.get('aac002') == id1} AAE002={b1.get('aae002')}(应209903)")
    r = proc("PKG_税务接口.PRC_实际纳税回盘提交", {"ace100": str(B_SJ)})
    b1 = dump("实际纳税-门过行-提交后", "tc31_bp", f"id={ID_SJ1}")
    b2 = dump("实际纳税-门不过行-提交后", "tc31_bp", f"id={ID_SJ2}")
    t31 = dump("实际纳税-TC31产物", "tc31", f"aac003='{NAME}' AND aae002=209903")
    ok = (r.get("appCode") == 1
          and b1.get("ace10a") == "1" and b2.get("ace10a") == "1"
          and t31 and eqv(6000, t31.get("atc311")) and eqv(54000, t31.get("atc312"))
          and eqv(123, t31.get("atc31z_1")) and eqv(0, t31.get("atc31z_2"))
          and eqv(123, t31.get("atc93bg")) and t31.get("aae100") == "1")
    rec("实际纳税-提交(双分支)", ok,
        f"appCode={r.get('appCode')} 标位={b1.get('ace10a')}/{b2.get('ace10a')}(应1/1) "
        f"TC31行={'在' if t31 else '无'}(门过应落/门不过应无) "
        f"311/312/Z1/Z2/BG={t31.get('atc311') if t31 else None},{t31.get('atc312') if t31 else None},"
        f"{t31.get('atc31z_1') if t31 else None},{t31.get('atc31z_2') if t31 else None},"
        f"{t31.get('atc93bg') if t31 else None}(应6000,54000,123,0,123)")

    # ── 税务员工导入对 (2参; 过程内造新人) ──
    sql(f"INSERT INTO tc32_bp (id, ace100, aac002, aac003, aae002, abp005, aae011) VALUES ("
        f"{ID_STF}, {B_YG}, '{id_stf}', '{NAME_STF}', 209901, '1', 'jiaq')")
    r = proc("PKG_税务接口.PRC_税务员工导入校验", {"ace100": str(B_YG), "aae011": "jiaq"})
    bp = dump("员工导入-校验后", "tc32_bp", f"id={ID_STF}")
    ok = r.get("appCode") == 1 and bp.get("ace10a") == "3"
    rec("员工导入-校验", ok, f"appCode={r.get('appCode')} ACE10A={bp.get('ace10a')}(应3)")
    r = proc("PKG_税务接口.PRC_税务员工导入提交", {"ace100": str(B_YG), "aae011": "jiaq"})
    bp = dump("员工导入-提交后", "tc32_bp", f"id={ID_STF}")
    a01 = dump("员工导入-AC01造入", "ac01", f"aac003='{NAME_STF}'")
    t32 = dump("员工导入-TC32产物", "tc32", f"aac003='{NAME_STF}' AND aae002=209901")
    ok = (r.get("appCode") == 1 and bp.get("ace10a") == "1"
          and a01 and a01.get("aac002") == id_stf and a01.get("aac004") == gstf
          and a01.get("aae011") == "jiaq" and a01.get("baz001") and a01.get("baz002")
          and t32 and t32.get("ryzt") == "1"
          and t32.get("aac001") == a01.get("aac001"))
    rec("员工导入-提交", ok,
        f"appCode={r.get('appCode')} ACE10A={bp.get('ace10a')}(应1) AC01={'在' if a01 else '无'}"
        f"(配号 baz001/baz002={a01.get('baz001') if a01 else None}/{a01.get('baz002') if a01 else None} "
        f"aac004={a01.get('aac004') if a01 else None}) TC32.RYZT={t32.get('ryzt') if t32 else None}(应1) "
        f"AC001贯通={'✓' if t32 and a01 and t32.get('aac001') == a01.get('aac001') else '✗'}")

    # ── 卷40㉝ 错误面补弹: appCode 照常 1, 失败只写行上 ACE10B ──
    sql(f"INSERT INTO tc30_bp (id, ace100, aac002, aac003, abp003, abp00b) VALUES ("
        f"{ID_JIN + 1}, {B_JIN}, 'BADID', '{NAME}', '2099-01-15', '111')")
    r = proc("PKG_税务接口.PRC_薪金所得回盘校验", {"ace100": str(B_JIN)})
    bad = sql_row(f"SELECT ace10a, ace10b FROM tc30_bp WHERE id={ID_JIN + 1}")
    good = sql_row(f"SELECT ace10a FROM tc30_bp WHERE id={ID_JIN}")
    # 好行此前已被提交标 '1'; 校验游标只取 NULL/'2' 行 → 好行不被重碰仍 '1' 即未受扰
    ok = (r.get("appCode") == 1 and bad and bad.get("ace10a") == "2"
          and bad.get("ace10b") == "公民身份证号码不合法|" and good.get("ace10a") == "1")
    rec("㉝错误面-薪金坏证", ok,
        f"appCode={r.get('appCode')}(应1照常) 坏行={bad.get('ace10a')}/'{bad.get('ace10b')}' "
        f"好行={good.get('ace10a')}(应1不受扰——校验游标只碰 NULL/2 行)")
    sql(f"INSERT INTO tc32_bp (id, ace100, aac002, aac003, aae002, abp005, aae011) VALUES ("
        f"{ID_STF + 1}, {B_YG}, '{id1}', '张三冒名', 209901, '1', 'jiaq')")
    r = proc("PKG_税务接口.PRC_税务员工导入校验", {"ace100": str(B_YG), "aae011": "jiaq"})
    dup = sql_row(f"SELECT ace10a, ace10b FROM tc32_bp WHERE id={ID_STF + 1}")
    ok = (r.get("appCode") == 1 and dup and dup.get("ace10a") == "2"
          and dup.get("ace10b") == "该身份证号码已登记基本信息，姓名为【重放回盘员】|")
    rec("㉝错误面-员工导入重名", ok,
        f"appCode={r.get('appCode')}(应1) 行={dup.get('ace10a')}/'{dup.get('ace10b')}'")
    ID3 = id_full("22018319990101998")  # 第三身份(不在 AC01——NAME_STF 已于员工导入造入)
    sql(f"INSERT INTO tc31_bp (id, ace100, aac002, aac003, abp003, abp00j, abp00r, abp00y) VALUES ("
        f"{ID_SJ2 + 1}, {B_SJ}, '{ID3}', '重放路人甲', '2099-03-15', '6000', '54000', '9')")
    proc("PKG_税务接口.PRC_实际纳税回盘校验", {"ace100": str(B_SJ)})
    nom = sql_row(f"SELECT ace10a, ace10b FROM tc31_bp WHERE id={ID_SJ2 + 1}")
    ok = nom and nom.get("ace10a") == "2" and nom.get("ace10b") == "根据身份证号码和姓名未匹配到基本信息|"
    rec("㉝错误面-实际纳税无基本信息", ok,
        f"行={nom.get('ace10a') if nom else None}/'{nom.get('ace10b') if nom else None}'")

    # ── 修单051 任务3: TO_DATE 宽松度(斜分隔/紧凑串可解析, 月/日越界仍拒) ──
    for pid, dstr, ymexp in ((2099091198, '2099/01/15', 209901), (2099091197, '20990115', 209901)):
        sql(f"INSERT INTO tc30_bp (id, ace100, aac002, aac003, abp003, abp00b, abp00n) VALUES ("
            f"{pid}, {B_JIN}, '{id1}', '{NAME}', '{dstr}', '111', '60000')")
    proc("PKG_税务接口.PRC_薪金所得回盘校验", {"ace100": str(B_JIN)})
    s_slash = sql_row(f"SELECT ace10a, aae002 FROM tc30_bp WHERE id=2099091198")
    s_comp = sql_row(f"SELECT ace10a, aae002 FROM tc30_bp WHERE id=2099091197")
    s_bad = sql_row(f"SELECT ace10a FROM tc30_bp WHERE id=2099091199")
    ok = (s_slash.get("ace10a") == "3" and s_slash.get("aae002") == ymexp
          and s_comp.get("ace10a") == "3" and s_comp.get("aae002") == ymexp
          and s_bad.get("ace10a") == "2")
    rec("修单051-TO_DATE宽松度", ok,
        f"斜分隔='2099/01/15'→{s_slash.get('ace10a')}/AAE002={s_slash.get('aae002')}(应3/209901) "
        f"紧凑='20990115'→{s_comp.get('ace10a')}/{s_comp.get('aae002')}(应3/209901) "
        f"越界='2099-99-99'→{s_bad.get('ace10a')}(应2)")

    # ── 清场(与旧套件同口径) ──
    for stmt in [f"DELETE FROM tc30 WHERE aac003 IN ('{NAME}','{NAME_STF}')",
                 f"DELETE FROM tc30_bp WHERE ace100 IN ({B_JIN},{B_XGS})",
                 f"DELETE FROM tc30_bp04 WHERE ace100={B_XGS}",
                 f"DELETE FROM tc31 WHERE aac003='{NAME}'",
                 f"DELETE FROM tc31_bp WHERE ace100={B_SJ}",
                 f"DELETE FROM tc32 WHERE aac003='{NAME_STF}'",
                 f"DELETE FROM tc32_bp WHERE ace100={B_YG}",
                 f"DELETE FROM ac01 WHERE aac003 IN ('{NAME}','{NAME_STF}')",
                 f"DELETE FROM tb91 WHERE atb91z={ATC}",
                 f"DELETE FROM tc90 WHERE atc900={ATC}"]:
        sql(stmt)
    left = [sql(q) for q in
            [f"SELECT COUNT(*) FROM tc30 WHERE aac003 IN ('{NAME}','{NAME_STF}')",
             f"SELECT COUNT(*) FROM ac01 WHERE aac003 IN ('{NAME}','{NAME_STF}')",
             f"SELECT COUNT(*) FROM tc32 WHERE aac003='{NAME_STF}'",
             f"SELECT COUNT(*) FROM tc31 WHERE aac003='{NAME}'",
             f"SELECT COUNT(*) FROM tc30_bp WHERE ace100 IN ({B_JIN},{B_XGS},{B_SJ},{B_YG})",
             f"SELECT COUNT(*) FROM tc30_bp04 WHERE ace100={B_XGS}",
             f"SELECT COUNT(*) FROM tc31_bp WHERE ace100={B_SJ}",
             f"SELECT COUNT(*) FROM tc32_bp WHERE ace100={B_YG}",
             f"SELECT COUNT(*) FROM tc90 WHERE atc900={ATC}"]]
    rec("清场", all(v == "0" for v in left), f"残={left}")

    n_pass, n_all = len(PASS), len(PASS) + len(FAIL)
    print(f"\n== BC-08 回盘族新侧同判 {n_pass}/{n_all} " + ("全绿" if not FAIL else "有 FAIL: " + ",".join(FAIL)))
    sys.exit(0 if not FAIL else 1)


if __name__ == "__main__":
    main()
