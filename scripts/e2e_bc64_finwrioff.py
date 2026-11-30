#!/usr/bin/env python3
"""e2e_bc64_finwrioff.py — 财务核销族 12件 新旧同判 (桥单 20261201-064 B6-4)。
对象: PKG_财务 十过程(发票申请/个人欠费核销/取消个人核销/单位欠费核销/取消单位核销/
  单位一次性核销/取消单位一次性核销/单位垫付申请/单位垫付审核/垫付信息删除) +
  F.F_GET_MONEY + F.F_GET_CHDATE (打印面纯函数)。
夹具: 与旧侧探针 scripts/db/SupFinWrioffOld.java 逐字同源(ab01@20991201/tb97 20992101..103/
  tb96 20992201..204/trio 唯一 UK_T96/tb9a 预置 20992701,20992702/tc93 20992301..205/
  tc90 20992501(AAE00P='5')/tc8m 20992601(发放门 atc8m3='2')/tb98 20992401..403)。
判据: work/bc64_old.txt 逐值同判; 豁免列=序列配号(tb9a 新行 atb9a0/tb98 新行 atb980 走 seq)+
  时间列(aae036/aae136/aae111 族)+经办人(旧=yangww 新=jiaq)。
A档怪癖(台账): ①BBA200(主聚合)≠BAA200(代理聚合)两列 — 保险代理行 baa200 只进 bxdl;
  ②V_TC93_AB01 视图内建 aae214='1' → '工资信息尚未确认'消息经此视图不可达(死文案,统一报
  '无法查询到欠费信息'); ③单位欠费核销 tb96 查无静默续→'核销成功【0】元整';
  ④垫付审核 flag 段乱码时'审核类别不正确'中途 RETURN 跳过余行; ⑤审核门失败行仅计入
  msg 计数, appCode 仍=1; ⑥atb993 按字符集 INSTR 匹配('20992299' 含 '2' 即选 2 类);
  ⑦垫付删除查无拼 SQLERRM('...未查询到垫付信息ORA-01403: 未找到任何数据');
  ⑧F_GET_MONEY P_INDEX=0 → SUBSTR 位0视作1(首字符), 负位从尾数; ⑨F_GET_CHDATE 循环
  上界=原串长, 截位越界 NULL 拼接直通('20261201','y')=贰零贰陆; ⑩垫付删除=逻辑删
  DSTATUS='-1'(铁律8)。
用法: python3 scripts/e2e_bc64_finwrioff.py
"""
import json
import subprocess
import sys
import urllib.request
from urllib.parse import quote

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
USER = "jiaq"

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:70], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def rows(q):
    out = sql(q)
    return [ln for ln in out.split("\n") if ln] if out else []


def dec(v):
    from decimal import Decimal as D
    if v is None:
        return None
    try:
        d = D(str(v)).normalize()
        return str(d.quantize(1)) if d == d.to_integral_value() else str(d)
    except Exception:
        return str(v)


def normd(row):
    return '|'.join(dec(x) if x and x.replace('.', '').replace('-', '').isdigit() else (x or '') for x in row.split('|'))


def proc(name, body):
    req = urllib.request.Request(f"{BASE}/proc/{quote(name, safe='')}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def face(tag, name, body, ecode, emsg):
    r = proc(name, body)
    ok = r.get("appCode") == ecode and r.get("errMsg") == emsg
    rec(tag, ok, f"code={r.get('appCode')} msg={str(r.get('errMsg'))[:60]}")


def dump_cmp(tag, q, expected):
    got = sorted(normd(ln) for ln in rows(q))
    exp = sorted(normd(x) for x in expected)
    rec(tag, got == exp, "" if got == exp else f"got={got} exp={exp}")


TEARDOWN = [
    "DELETE FROM tb98 WHERE atb980 IN (20992401,20992402,20992403) OR tkey IN (20992201,20992202,20992203,20992204)",
    "DELETE FROM tb9a WHERE atb9a0 IN (20992701,20992702) OR atb970 IN (20992101,20992102,20992103) OR ukey IN (20992301,20992201)",
    "DELETE FROM tb97 WHERE atb970 IN (20992101,20992102,20992103)",
    "DELETE FROM tb96 WHERE atb960 IN (20992201,20992202,20992203,20992204)",
    "DELETE FROM tc93 WHERE atc930 BETWEEN 20992301 AND 20992305",
    "DELETE FROM tc90 WHERE atc900=20992501",
    "DELETE FROM tc8m WHERE atc8m0=20992601",
    "DELETE FROM ab01 WHERE aab001=20991201",
]

FIX = [
    "INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20991201, 999063, '核销探针户头', '核销探针单位')",
    "INSERT INTO tb97 (atb970, atb973, atb972, atb976, dstatus, aab004, aaa031) VALUES (20992101, 1000, 200, '1', '1', '核销探针单位', '核销探针户头')",
    "INSERT INTO tb97 (atb970, atb973, atb972, atb976, dstatus) VALUES (20992102, 50, 0, '1', '1')",
    "INSERT INTO tb97 (atb970, atb973, atb972, atb976, dstatus) VALUES (20992103, 800, 0, '3', '1')",
    # UK_T96 trio(atc937,aae002,atb930) 唯一: 20992204 用独立 trio 1/209905/20991205
    "INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992201, 300, 0, '1', 1, 209901, 20991201)",
    "INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992202, 200, 0, '2', 1, 209902, 20991201)",
    "INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992203, 150, 0, '2', 9, 209909, 20991209)",
    "INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992204, 120, 30, '1', 1, 209905, 20991205)",
    "INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus) VALUES (20992701, 20992101, 20992201, 100, '1', '1')",
    "INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus) VALUES (20992702, 20992101, 20992301, 100, '2', '1')",
    "INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93aa, bba200, atb90a, atc93bf, baa200, atc93be, atc93g, atc93p)" +
    " VALUES (20992301, 20992551, 20991251, 20991201, 209901, 209901, 1, '20992901', '核销甲', '22018319990101291', 20991201, '核销探针单位', 209901, 209901, '1', -500, '1', 100, 20, 10, 5, 7, 3, '0', '1')",
    "INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93aa, bba200, atb90a, atc93bf, atc93g, atc93p)" +
    " VALUES (20992302, 20992551, 20991251, 20991201, 209902, 209902, 1, '20992902', '核销乙', '22018319990101292', 20991201, '核销探针单位', 209902, 209902, '1', -300, '1', 80, 15, 8, 4, '0', '1')",
    "INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93g, atc93p)" +
    " VALUES (20992303, 20992551, 20991251, 20991201, 209903, 209903, 1, '20992903', '核销零欠', '22018319990101293', 20991201, '核销探针单位', 209903, 209903, '1', 0, '1', '0', '1')",
    "INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93g, atc93p)" +
    " VALUES (20992304, 20992551, 20991251, 20991201, 209904, 209904, 1, '20992904', '核销未确认', '22018319990101294', 20991201, '核销探针单位', 209904, 209904, '0', -400, '1', '0', '1')",
    "INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, baa200, atc93be, atc93g, atc93p)" +
    " VALUES (20992305, 20992501, 20991251, 20991201, 209901, 209901, 1, '20992905', '核销代理', '22018319990101295', 20991201, '核销探针单位', 209901, 209901, '1', 0, '1', 11, 13, '0', '1')",
    "INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c)" +
    " VALUES (20992501, 20991251, '3', 20991201, '20992905', '核销代理', '22018319990101295', '5', 209901, 20991201, '核销探针单位', '2099-01-01')",
    "INSERT INTO tc8m (atc8m0, atc8m3, aab001, atc937, atc931, atb930, atb931) VALUES (20992601, '2', 20991201, 9, 209909, 20991209, '发放门探针')",
    "INSERT INTO tb98 (atb980, tkey, atb981, atb982, dstatus, aae114) VALUES (20992401, 20992201, 200, '10', '1', '0')",
    "INSERT INTO tb98 (atb980, tkey, atb981, atb982, dstatus, aae114) VALUES (20992402, 20992202, 50, '20', '1', '1')",
    "INSERT INTO tb98 (atb980, tkey, atb981, atb982, dstatus, aae114) VALUES (20992403, 20992203, 80, '10', '1', '0')",
]


def main():
    print("=== bc64 财务核销族 e2e (桥单 20261201-064) ===")
    for t in TEARDOWN:
        sql(t)
    for f in FIX:
        sql(f)

    # ---------- F_GET 黄金 (bc64_old.txt L1-2, 16 值) ----------
    for i, (money, index, exp) in enumerate([(1234.56, 1, "6"), (1234.56, 5, "2"), (1234.56, 6, "1"),
                                             (1234.56, 7, "￥"), (1234.56, 8, ""), (None, 1, ""),
                                             (0, 1, "0"), (1234.56, 0, "1")]):
        r = proc("F.F_GET_MONEY", {"p_money": money, "p_index": index})
        rec(f"fget_money[{i}] ({money},{index})", r.get("result") == exp,
            f"got={r.get('result')!r} exp={exp!r}")
    for i, (d, t, exp) in enumerate([("2026-12-01", "y", "贰零贰陆"), ("2026-12-01", "m", "壹贰"),
                                     ("2026-12-01", "d", "零壹"), ("2026-12-01", None, "贰零贰陆壹贰零壹"),
                                     ("2026-12-01", "x", "贰零贰陆壹贰零壹"), ("20261201", "y", "贰零贰陆"),
                                     (None, "y", ""), ("2026-1a-01", "y", "贰零贰陆")]):
        body = {"p_date": d} if t is None else {"p_date": d, "p_type": t}
        r = proc("F.F_GET_CHDATE", body)
        rec(f"fget_chdate[{i}] ({d},{t})", r.get("result") == exp,
            f"got={r.get('result')!r} exp={exp!r}")

    # ---------- 单位一次性核销 + 取消 ----------
    face("一次性.正弹300", "PKG_财务.PRC_单位一次性核销",
         {"atb970": "20992101", "atb9a1": "300", "aae013": "探针一次性备注", "aae011": USER},
         1, "核销成功，核销金额：【300】元整")
    dump_cmp("一次性.tb97a", "SELECT atb973, atb972 FROM tb97 WHERE atb970=20992101", ["700|500"])
    a0ycx = sql("SELECT MAX(atb9a0) FROM tb9a WHERE atb9a2='3'")
    face("一次性.取消", "PKG_财务.PRC_取消单位一次性核销",
         {"atb9a0": a0ycx, "aae011": USER}, 1, "取消核销成功")
    dump_cmp("一次性.tb97b", "SELECT atb973, atb972 FROM tb97 WHERE atb970=20992101", ["1000|200"])
    face("一次性.0门", "PKG_财务.PRC_单位一次性核销",
         {"atb970": "20992101", "atb9a1": "0", "aae011": USER}, -1, "核销失败，原因为清欠金额不能为0")
    face("一次性.余额门", "PKG_财务.PRC_单位一次性核销",
         {"atb970": "20992101", "atb9a1": "99999", "aae011": USER},
         -1, "核销失败，原因为清欠金额不能大于到账余额，该到账余额为【1000】")
    face("一次性.查无", "PKG_财务.PRC_单位一次性核销",
         {"atb970": "20999999", "atb9a1": "100", "aae011": USER},
         -1, "核销失败，原因为无法查询到到账信息")

    # ---------- 单位欠费核销 ----------
    face("单位核销.部分50", "PKG_财务.PRC_单位欠费核销",
         {"atb960": "20992201", "atb970": "20992102", "aae011": USER}, 1, "核销成功，核销金额：【50】元整")
    face("单位核销.一次性门", "PKG_财务.PRC_单位欠费核销",
         {"atb960": "20992201", "atb970": "20992103", "aae011": USER},
         -1, "核销失败，原因为被选中的到账记录用于一次性代理费核销，不能再用于欠费核销")
    face("单位核销.全额150", "PKG_财务.PRC_单位欠费核销",
         {"atb960": "20992201", "atb970": "20992101", "aae011": USER}, 1, "核销成功，核销金额：【150】元整")
    dump_cmp("单位核销.tb96a", "SELECT atb960, atb961, atb962, atb96z FROM tb96 WHERE atb960 IN (20992201,20992202)",
             ["20992201|300|200|0", "20992202|200|0|2"])
    dump_cmp("单位核销.tb97c", "SELECT atb970, atb973, atb972 FROM tb97 WHERE atb970 IN (20992101,20992102)",
             ["20992101|850|350", "20992102|0|50"])
    face("单位核销.查无静默0", "PKG_财务.PRC_单位欠费核销",
         {"atb960": "20999999", "atb970": "20992101", "aae011": USER}, 1, "核销成功，核销金额：【0】元整")

    # ---------- 取消单位核销 ----------
    a0dw = sql("SELECT MAX(atb9a0) FROM tb9a WHERE atb9a2='1' AND ukey=20992201 AND atb9a1=150")
    face("取消单位核销", "PKG_财务.PRC_取消单位核销",
         {"atb9a0": a0dw, "aae011": USER}, 1, "取消核销成功")
    dump_cmp("取消单位核销.tb96b", "SELECT atb96z, atb962 FROM tb96 WHERE atb960=20992201", ["1|50"])

    # ---------- 个人欠费核销 ----------
    face("个人核销.全额400", "PKG_财务.PRC_个人欠费核销",
         {"atc930": "20992301", "atb970": "20992101", "aae011": USER}, 1, "核销成功，核销金额：【400】元整")
    for tag, c930 in [("个人核销.零欠门", "20992303"), ("个人核销.未确认门(视图滤)", "20992304"),
                      ("个人核销.查无", "20999999")]:
        face(tag, "PKG_财务.PRC_个人欠费核销",
             {"atc930": c930, "atb970": "20992101", "aae011": USER},
             -1, "核销失败，原因为无法查询到欠费信息")
    face("个人核销.user查无", "PKG_财务.PRC_个人欠费核销",
         {"atc930": "20992301", "atb970": "20992101", "aae011": "ZZZZZZ"},
         -1, "核销失败，原因为无法查询到经办人信息")
    dump_cmp("个人核销.tb9a", "SELECT atb970, ukey, atb9a1, atb9a2, dstatus FROM tb9a WHERE ukey IN (20992301,20992201) ORDER BY ukey, atb9a1",
             ["20992102|20992201|50|1|1", "20992101|20992201|100|1|1", "20992101|20992201|150|1|-1",
              "20992101|20992301|100|2|1", "20992101|20992301|400|2|1"])
    dump_cmp("个人核销.tc93w", "SELECT atc93w, atc93e FROM tc93 WHERE atc930=20992301", ["0|-500"])
    a0gr = sql("SELECT MAX(atb9a0) FROM tb9a WHERE atb9a2='2' AND ukey=20992301 AND atb9a1=400")
    face("取消个人核销", "PKG_财务.PRC_取消个人核销",
         {"atb9a0": a0gr, "aae011": USER}, 1, "取消核销成功")
    dump_cmp("取消个人核销.tb97d", "SELECT atb973, atb972 FROM tb97 WHERE atb970=20992101", ["1000|200"])
    dump_cmp("取消个人核销.tc93w2", "SELECT atc93w FROM tc93 WHERE atc930=20992301", ["1"])
    face("取消个人核销.查无", "PKG_财务.PRC_取消个人核销",
         {"atb9a0": "20999999", "aae011": USER}, -1, "取消核销失败，原因为无法查询到核销信息")
    face("取消个人核销.user查无", "PKG_财务.PRC_取消个人核销",
         {"atb9a0": "20999998", "aae011": "ZZZZZZ"}, -1, "取消核销失败，原因为无法查询到经办人信息")

    # ---------- 垫付申请 ----------
    face("垫付申请.已申请402", "PKG_财务.PRC_单位垫付申请",
         {"atb960": "20992202", "aae011": USER}, -1, "垫付失败，原因为该欠费已申请了垫付")
    face("垫付申请.已申请401", "PKG_财务.PRC_单位垫付申请",
         {"atb960": "20992201", "aae011": USER}, -1, "垫付失败，原因为该欠费已申请了垫付")
    face("垫付申请.正弹90", "PKG_财务.PRC_单位垫付申请",
         {"atb960": "20992204", "aae011": USER}, 1, "垫付成功，垫付金额：【90】元整")
    face("垫付申请.查无", "PKG_财务.PRC_单位垫付申请",
         {"atb960": "20999999", "aae011": USER}, -1, "垫付失败，原因为无法查询到欠费信息")
    dump_cmp("垫付申请.tb98a", "SELECT tkey, atb981, atb982, dstatus, aae114 FROM tb98 WHERE tkey IN (20992201,20992202,20992204) ORDER BY tkey, atb981",
             ["20992201|200|10|1|0", "20992202|50|20|1|1", "20992204|90|10|1|0"])
    dump_cmp("垫付申请.tb96c", "SELECT atb960, atb96z FROM tb96 WHERE atb960 IN (20992201,20992202,20992204)",
             ["20992201|1", "20992202|2", "20992204|2"])
    face("垫付申请.user查无", "PKG_财务.PRC_单位垫付申请",
         {"atb960": "20992201", "aae011": "ZZZZZZ"}, -1, "核销失败，原因为无法查询到经办人信息")

    # ---------- 垫付审核 ----------
    face("垫付审核.401全额通过", "PKG_财务.PRC_单位垫付审核",
         {"atb980": "20992401", "flag": "1", "aae011": USER},
         1, "操作成功：1条；操作失败：0条，失败原因为工资已经进入发放流程，不能再操作")
    face("垫付审核.402部分通过", "PKG_财务.PRC_单位垫付审核",
         {"atb980": "20992402", "flag": "1", "aae011": USER},
         1, "操作成功：1条；操作失败：0条，失败原因为工资已经进入发放流程，不能再操作")
    face("垫付审核.403发放门失败", "PKG_财务.PRC_单位垫付审核",
         {"atb980": "20992403", "flag": "2", "aae011": USER},
         1, "操作成功：0条；操作失败：1条，失败原因为工资已经进入发放流程，不能再操作")
    face("垫付审核.user查无", "PKG_财务.PRC_单位垫付审核",
         {"atb980": "20992403", "flag": "2", "aae011": USER + "X"}, -1, "核销失败，原因为无法查询到经办人信息")
    face("垫付审核.类别错", "PKG_财务.PRC_单位垫付审核",
         {"atb980": "20992403", "flag": "9", "aae011": USER}, -1, "垫付审核失败，原因为：审核类别不正确")
    face("垫付审核.查无静默00", "PKG_财务.PRC_单位垫付审核",
         {"atb980": "20999999", "flag": "1", "aae011": USER},
         1, "操作成功：0条；操作失败：0条，失败原因为工资已经进入发放流程，不能再操作")
    dump_cmp("垫付审核.tb98b", "SELECT tkey, atb981, atb982, aae114 FROM tb98 WHERE tkey IN (20992201,20992202,20992203) AND atb980 IN (20992401,20992402,20992403) ORDER BY tkey",
             ["20992201|200|10|1", "20992202|50|20|1", "20992203|80|10|0"])
    dump_cmp("垫付审核.tb96d", "SELECT atb960, atb96z, atb962 FROM tb96 WHERE atb960 IN (20992201,20992202,20992203,20992204)",
             ["20992201|2|50", "20992202|2|0", "20992203|2|0", "20992204|2|30"])
    # flag=2 正弹: 新申请行(独立 trio 不撞发放门) → 回退 tb96z='1'/atb962=0
    a0df = sql("SELECT MAX(atb980) FROM tb98 WHERE tkey=20992204 AND dstatus='1'")
    face("垫付审核.flag2正弹", "PKG_财务.PRC_单位垫付审核",
         {"atb980": a0df, "flag": "2", "aae011": USER},
         1, "操作成功：1条；操作失败：0条，失败原因为工资已经进入发放流程，不能再操作")
    dump_cmp("垫付审核.tb98b2", "SELECT tkey, atb981, atb982, aae114 FROM tb98 WHERE tkey=20992204 AND dstatus='1'",
             ["20992204|90|10|0"])
    dump_cmp("垫付审核.tb96d2", "SELECT atb96z, atb962 FROM tb96 WHERE atb960=20992204", ["1|0"])

    # ---------- 垫付删除 ----------
    face("垫付删除.已审门", "PKG_财务.PRC_垫付信息删除",
         {"atb980": "20992402"}, -1, "不符合删除条件，原因为：垫付信息已经审核通过")
    face("垫付删除.正弹(逻辑删)", "PKG_财务.PRC_垫付信息删除",
         {"atb980": "20992403"}, 1, "操作成功")
    face("垫付删除.查无", "PKG_财务.PRC_垫付信息删除",
         {"atb980": "20999999"}, -1, "删除垫付信息失败，原因为：未查询到垫付信息ORA-01403: 未找到任何数据")
    dump_cmp("垫付删除.tb98c", "SELECT atb980, dstatus, aae114 FROM tb98 WHERE atb980 IN (20992401,20992402,20992403) ORDER BY atb980",
             ["20992401|1|1", "20992402|1|1", "20992403|-1|0"])

    # ---------- 发票申请 ----------
    def fp(tag, b960, b993, exp, ecode=1, emsg=None):
        r = proc("PKG_财务.PRC_发票申请", {"atb960": b960, "atb993": b993})
        if ecode == 1:
            ok = r.get("appCode") == 1 and all(dec(r.get(k)) == v for k, v in exp.items())
            got = {k: dec(r.get(k)) for k in exp}
            rec(tag, ok, "" if ok else f"got={got} exp={exp}")
        else:
            ok = r.get("appCode") == -1 and r.get("errMsg") == emsg and all(
                r.get(k) is None for k in ("atb994_1", "atb994_2", "atb994_3", "atb994_4", "atb994_5", "atb994_8", "atb994"))
            rec(tag, ok, "" if ok else f"code={r.get('appCode')} msg={r.get('errMsg')}")

    m345 = "无法申请发票，原因是不能同时选择劳务派遣服务费、人事代理管理费和劳务派遣管理费！"
    fp("发票.汇总1=239", "20992201,20992202", "1",
       {"atb994_1": "239", "atb994_2": "0", "atb994_3": "0", "atb994_4": "0", "atb994_5": "0", "atb994_8": "0", "atb994": "239"})
    fp("发票.35互斥", "20992201,20992202", "35", None, -1, "无法申请发票，原因是不能同时选择劳务派遣服务费、劳务派遣管理费！")
    fp("发票.8=44(BBA200≠BAA200)", "20992201,20992203", "8",
       {"atb994_1": "0", "atb994_2": "0", "atb994_3": "0", "atb994_4": "0", "atb994_5": "0", "atb994_8": "44", "atb994": "44"})
    fp("发票.12互斥", "20992201", "12", None, -1, "无法申请发票，原因是不能同时选择人事代理服务费和劳务派遣员工工资！")
    fp("发票.345互斥", "20992201", "345", None, -1, m345)
    fp("发票.34互斥", "20992201", "34", None, -1, "无法申请发票，原因是不能同时选择劳务派遣服务费、人事代理管理费！")
    fp("发票.atb993含2字符集", "20992201", "20992299",
       {"atb994_1": "0", "atb994_2": "144", "atb994_3": "0", "atb994_4": "0", "atb994_5": "0", "atb994_8": "0", "atb994": "144"})
    fp("发票.查无静默1=144", "20992201,20999999", "1",
       {"atb994_1": "144", "atb994_2": "0", "atb994_3": "0", "atb994_4": "0", "atb994_5": "0", "atb994_8": "0", "atb994": "144"})

    # ---------- 清场 + 零残留 ----------
    for t in TEARDOWN:
        sql(t)
    resid = [
        ("tb98", "SELECT COUNT(1) FROM tb98 WHERE atb980 IN (20992401,20992402,20992403) OR tkey IN (20992201,20992202,20992203,20992204)"),
        ("tb9a", "SELECT COUNT(1) FROM tb9a WHERE atb9a0 IN (20992701,20992702) OR atb970 IN (20992101,20992102,20992103) OR ukey IN (20992301,20992201)"),
        ("tb97", "SELECT COUNT(1) FROM tb97 WHERE atb970 IN (20992101,20992102,20992103)"),
        ("tb96", "SELECT COUNT(1) FROM tb96 WHERE atb960 IN (20992201,20992202,20992203,20992204)"),
        ("tc93", "SELECT COUNT(1) FROM tc93 WHERE atc930 BETWEEN 20992301 AND 20992305"),
        ("tc90", "SELECT COUNT(1) FROM tc90 WHERE atc900=20992501"),
        ("tc8m", "SELECT COUNT(1) FROM tc8m WHERE atc8m0=20992601"),
        ("ab01", "SELECT COUNT(1) FROM ab01 WHERE aab001=20991201"),
    ]
    for tag, q in resid:
        v = sql(q)
        rec(f"清场.{tag}", v == "0", f"residue={v}")

    print(f"\n=== PASS={len(PASS)} FAIL={len(FAIL)} ===")
    if FAIL:
        print("FAILED:", *FAIL, sep="\n  ")
        sys.exit(1)


if __name__ == "__main__":
    main()
