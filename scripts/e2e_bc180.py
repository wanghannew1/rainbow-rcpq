#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""180 批探针: 五窗决策族实施验证(b, work/batch180_kaoju.md)。
覆盖: ①'25' else 支 doJbbgBack 物理删特征节(旧 jbbgsh.js :34-37 双 deleteAllRows 同语义;
旧服务端撤回=物理删既定语义 tdbdService.java :240-241/:394) ②'25' '3' 支 doJbbg 九表广播
+tb91 applyTb91 不覆写证(atb911/atb91z 保留) ③'24' doYgdzsh 特征节('3' 三字段+atb90r 分支
/'4' 支; 旧 ygdzsh.js :73-91) ④'22' doRenewAll 消费客户端 aae100(旧 tdbdService.java :303
同构; 客户端分支 renewall.js :29-43 由 JS 侧实装, 探针仿真其形状) ⑤静态锚(confirm 全角句号
verbatim/五窗无活门注释/DLGS q 腿)。
夹具带 209979xxx(隔离键位段); USER=liuxch 系(175 修订一 §五)。单跑勿与回归并行(067 课)。"""
import json
import subprocess
import urllib.request
import urllib.error
from urllib.parse import quote

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
PASS, FAIL = [], []

FXT = {
    "tb91_25a": 209979201, "tc92_a": 209979202,   # ①else 删腿
    "tb91_25b": 209979211, "tc92_b": 209979212, "aac001_b": 20990984,  # ②'3' 支
    "tb91_24a": 209979221, "tc90_24a": 209979222, "ab001_a": 209912001,  # ③'24' '3' 支
    "tb91_24b": 209979231, "tc90_24b": 209979232,                        # ③'24' '4' 支
    "tb91_22": 209979241, "old1": 209979242, "old2": 209979243,
    "ren1": 209979244, "ren2": 209979245, "aac001_d": 20990985,          # ④'22'(隔离 aac001,
                                                                         # 免被 B 段九表广播改写 aac002)
}


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅" if ok else "❌"), name, ("— " + detail if detail else ""))


def sql(q):
    r = subprocess.run(["psql", PG, "-tAc", q], capture_output=True, text=True)
    if r.returncode != 0:
        print("SQL-ERR:", q[:80], r.stderr.strip().splitlines()[:1])
    return (r.stdout or "").strip()


def http(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode()
            try:
                return resp.status, json.loads(raw)
            except Exception:
                return resp.status, raw
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.load(e)
        except Exception:
            return e.code, {}


def interact_post(code, body):
    return http("POST", "/interaction/" + quote(code), body)


TC90_COLS = ("atc900, atb90r, aaa203, aaa503, aaa603, aae002, atc90p, atc90w, atc90pa, atc90r,"
             " aab299, bab305, aae00b, aab004, aac003, aac001, aab001_1, id_1, aab004_1, aae100,"
             " atb910, atb900, aac002")
ID11 = "110101199001010011"
ID33 = "110101199001020033"


def setup():
    cleanup()
    # ① '25' else 删腿
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) "
        f"VALUES ({FXT['tb91_25a']}, '25', {FXT['tc92_a']}, '2', '')")
    sql(f"INSERT INTO tc92 (atc920, atc900, atb910, aac001, aac002, aac002_, aac003, aac003_, aac004, aac004_) "
        f"VALUES ({FXT['tc92_a']}, {FXT['tc92_a']}, {FXT['tb91_25a']}, {FXT['aac001_b']}, '{ID11}', "
        f"'{ID11}', '180探针员', '180探针员', '汉族', '汉族')")
    # ② '25' '3' 支 (tb91 带可判保留列 atb91z/atb900)
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) "
        f"VALUES ({FXT['tb91_25b']}, '25', {FXT['tc92_b']}, '2', '原900')")
    sql(f"INSERT INTO tc92 (atc920, atc900, atb910, aac001, aac002, aac002_, aac003, aac003_, aac004, aac004_, aac006) "
        f"VALUES ({FXT['tc92_b']}, {FXT['tc92_b']}, {FXT['tb91_25b']}, {FXT['aac001_b']}, "
        f"'110101199001012222', '{ID11}', '180新名', '180探针员', '汉族', '汉族', '1990-01-01')")
    sql(f"INSERT INTO ac01 (aac001, aac002, aac003, aac004, aab004) "
        f"VALUES ({FXT['aac001_b']}, '{ID11}', '180探针员', '汉族', '180探针单位')")
    # ③ '24' '3'/'4' 两支
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) "
        f"VALUES ({FXT['tb91_24a']}, '24', {FXT['tc90_24a']}, '2', '')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['tc90_24a']}, '2', 202504, 202504, 202504, 202601,"
        f" '0', '0', '0', '2', '299', '305', 'B000180', '原单位', '180探针员', {FXT['aac001_d']},"
        f" 0, '旧ID', '旧部门', '1', {FXT['tb91_24a']}, NULL, '{ID11}')")
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) "
        f"VALUES ({FXT['tb91_24b']}, '24', {FXT['tc90_24b']}, '2', '')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['tc90_24b']}, '2', 202504, 202504, 202504, 202601,"
        f" '0', '0', '0', '2', '299', '305', 'B000180', '原单位', '180探针员', {FXT['aac001_d']},"
        f" 0, '旧ID', '旧部门', '1', {FXT['tb91_24b']}, NULL, '{ID11}')")
    sql(f"INSERT INTO ab01 (aab001, aab004, id) "
        f"VALUES ({FXT['ab001_a']}, '180调转目标单位', 'AB180ID')")
    # ④ '22': tb91.atb900=逗号分隔旧协议号; old1/ren1=人 ...011, old2/ren2=人 ...033
    # (doRenewAll 按 aac002 匹配 renew 行=旧 :302 同构 firstOrNull, 同人会被吞, 故分两人)
    sql(f"INSERT INTO tb91 (atb910, atb911, atb91z, atb912, atb900) "
        f"VALUES ({FXT['tb91_22']}, '22', {FXT['old1']}, '2', '{FXT['old1']},{FXT['old2']}')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['old1']}, '3', 202504, 202504, 202504, 202601,"
        f" '0', '0', '0', '2', '299', '305', 'B000180', '单位1', '180探针员', {FXT['aac001_d']},"
        f" 0, '旧ID', '旧部门', '1', {FXT['tb91_22']}, NULL, '{ID11}')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['old2']}, '3', 202504, 202504, 202504, 202601,"
        f" '0', '0', '0', '2', '299', '305', 'B000180', '单位1', '180探针员', {FXT['aac001_d']},"
        f" 0, '旧ID', '旧部门', '1', {FXT['tb91_22']}, NULL, '{ID33}')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['ren1']}, '2', 202504, 202504, 202504, 202601,"
        f" '0', '0', '0', '2', '299', '305', 'B000180', '单位1', '180探针员', {FXT['aac001_d']},"
        f" 0, '旧ID', '旧部门', '1', {FXT['tb91_22']}, NULL, '{ID11}')")
    sql(f"INSERT INTO tc90 ({TC90_COLS}) VALUES ({FXT['ren2']}, '2', 202504, 202504, 202504, 209912,"
        f" '0', '0', '0', '2', '299', '305', 'B000180', '单位1', '180探针员', {FXT['aac001_d']},"
        f" 0, '旧ID', '旧部门', '1', {FXT['tb91_22']}, NULL, '{ID33}')")


def cleanup():
    ids = ",".join(str(v) for v in FXT.values() if isinstance(v, int))
    sql(f"DELETE FROM tb91 WHERE atb910 IN ({ids}) OR atb91z IN ({ids})")
    sql(f"DELETE FROM tc92 WHERE atc920 IN ({FXT['tc92_a']},{FXT['tc92_b']})")
    sql(f"DELETE FROM tc90 WHERE atc900 IN ({ids})")
    sql(f"DELETE FROM ab01 WHERE aab001={FXT['ab001_a']}")
    sql(f"DELETE FROM ac01 WHERE aac001={FXT['aac001_b']}")


def main():
    setup()
    # ---------- ⑤ 静态锚 ----------
    js = open("rcpq-web/src/main/resources/static/js/pages/audit.js", encoding="utf-8").read()
    rec("S1 confirm 文案 verbatim(全角句号, jbbgsh.js:19)",
        "审核通过将同步基本信息、派遣员工信息，是否确定审核该变更申请。" in js)
    rec("S2 五窗无活门注释(xinqsh/ygdzsh/renewall :7 注释·dzjsdy 无 connect·jbbgsh 无函数)",
        "无活必录联动" in js)
    rec("S3 DLGS['24'] ab01Store q 腿+kind=doYgdzsh",
        '"ab01Store", { aab001: "atb900" }' in js and 'kind: "doYgdzsh"' in js)
    rec("S4 DLGS['22'] tc90Store_renew q 腿+DLGS['25'] tc92Store q 腿",
        '"tc90Store_renew", { atb910: "atb910" }' in js and '"tc92Store", { atc920: "atb91z" }' in js)
    rec("S5 旧 update 硬编码支摘除", 'kind === "update"' not in js)

    # ---------- ① '25' else → doJbbgBack 物理删 ----------
    st, r = interact_post("REQ-tdbd_dialog_jbbgsh-save",
                          {"tc92": {"atc920": FXT["tc92_a"]},
                           "tb91": {"atb910": FXT["tb91_25a"], "atb911": "25"}})
    inner = (r or {}).get("doJbbgBack", {})
    rec("A1 REQ-tdbd_dialog_jbbgsh-save 特征节路由 200", st == 200, f"http={st}")
    rec("A2 doJbbgBack 双删计数 1/1",
        inner.get("deletedTc92") == 1 and inner.get("deletedTb91") == 1, json.dumps(inner, ensure_ascii=False))
    rec("A3 tc92 行物理删", sql(f"SELECT count(*) FROM tc92 WHERE atc920={FXT['tc92_a']}") == "0")
    rec("A4 tb91 行物理删", sql(f"SELECT count(*) FROM tb91 WHERE atb910={FXT['tb91_25a']}") == "0")

    # ---------- ② '25' '3' 支 → doJbbg 九表广播+applyTb91 不覆写 ----------
    st, r = interact_post("REQ-f6dcdbe7e8d14efab9ff23267cf8316d",
                          {"tc92": {"atc920": FXT["tc92_b"], "aac001": FXT["aac001_b"],
                                    "aac002": "110101199001012222", "aac003": "180新名",
                                    "aac004": "汉族", "aac006": "1990-01-01"},
                           "tb91": {"atb910": FXT["tb91_25b"], "atb912": "3", "aae013": "180通过",
                                    "bae011": "liuxch", "bae017": "4101", "bae019": "刘雪 cherish",
                                    "bae020": "吉林省彩虹人才开发咨询服务有限公司", "bae022": "120114",
                                    "bae036": "2026-12-07 12:00:00"}})
    inner = (r or {}).get("doJbbg", {})
    rec("B1 REQ-f6cdbe7 doJbbg 200", st == 200, f"http={st}")
    n = int(inner.get("updatedRows") or 0)
    rec("B2 广播行数>=2(AC01 族 aac002+aac003 两支; 具体表以 B4 断言为准)", n >= 2, f"updatedRows={n}")
    row = sql(f"SELECT atb912||'|'||coalesce(aae013,'')||'|'||coalesce(atb911,'NULL')||'|'||"
              f"coalesce(atb91z::text,'NULL')||'|'||coalesce(atb900,'NULL') FROM tb91 WHERE atb910={FXT['tb91_25b']}")
    rec("B3 tb91 决策落库+未提供列不覆写(atb911/atb91z/atb900 保留)",
        row == f"3|180通过|25|{FXT['tc92_b']}|原900", f"row={row!r}")
    ac = sql(f"SELECT aac002||'|'||aac003 FROM ac01 WHERE aac001={FXT['aac001_b']}")
    rec("B4 AC01 广播 aac002/aac003", ac == "110101199001012222|180新名", f"ac01={ac!r}")
    tb = sql(f"SELECT coalesce(bae011,'') FROM tb91 WHERE atb910={FXT['tb91_25b']}")
    rec("B5 tb91 bae011 客户端戳落库(stamp91 bae 六戳仿真)", tb == "liuxch", f"bae011={tb!r}")

    # ---------- ③ '24' doYgdzsh 特征节 ----------
    st, r = interact_post("REQ-tdbd_dialog_ygdzsh-tc90Store-Save",
                          {"tc90": {"atc900": FXT["tc90_24a"], "atb90r": "3",
                                    "aab001_1": FXT["ab001_a"], "id_1": "AB180ID",
                                    "aab004_1": "180调转目标单位"},
                           "tb91": {"atb910": FXT["tb91_24a"], "atb912": "3", "aae013": "调转通过"}})
    inner = (r or {}).get("doYgdzsh", {})
    rec("C1 ygdzsh-save 特征节路由 200", st == 200, f"http={st}")
    rec("C2 doYgdzsh atb90r='3'", inner.get("atb90r") == "3", json.dumps(inner, ensure_ascii=False))
    row = sql(f"SELECT atb90r||'|'||coalesce(aab001_1::text,'N')||'|'||coalesce(id_1,'N')||'|'||"
              f"coalesce(aab004_1,'N') FROM tc90 WHERE atc900={FXT['tc90_24a']}")
    rec("C3 tc90 atb90r='3'+ab01 三字段落库",
        row == f"3|{FXT['ab001_a']}|AB180ID|180调转目标单位", f"row={row!r}")
    row = sql(f"SELECT atb912||'|'||coalesce(atb911,'NULL') FROM tb91 WHERE atb910={FXT['tb91_24a']}")
    rec("C4 tb91 决策落库+atb911 保留", row == "3|24", f"row={row!r}")
    # '4' 支
    st, r = interact_post("REQ-tdbd_dialog_ygdzsh-tc90Store-Save",
                          {"tc90": {"atc900": FXT["tc90_24b"], "atb90r": "4"},
                           "tb91": {"atb910": FXT["tb91_24b"], "atb912": "4", "aae013": "不通过"}})
    row = sql(f"SELECT atb90r FROM tc90 WHERE atc900={FXT['tc90_24b']}")
    tbrow = sql(f"SELECT atb912||'|'||coalesce(aae013,'') FROM tb91 WHERE atb910={FXT['tb91_24b']}")
    rec("C5 '4' 支 tc90.atb90r='4'+tb91 决策", row == "4" and tbrow == "4|不通过",
        f"tc90={row!r} tb91={tbrow!r}")

    # ---------- ④ '22' doRenewAll 消费客户端 aae100 ----------
    # 客户端分支(renewall.js :29-38)仿真: ren1 aae002=202601≤当月→aae100='1'; ren2 aae002=209912>当月→'0'
    st, r = interact_post("REQ-tdbd_dialog_renewall-save",
                          {"new": [{"atc900": FXT["ren1"], "aac002": ID11,
                                    "aae100": "1", "atb90r": "3", "aae002": "202601"},
                                   {"atc900": FXT["ren2"], "aac002": ID33,
                                    "aae100": "0", "atb90r": "3", "aae002": "209912"}],
                           "tb91": {"atb910": FXT["tb91_22"], "atb912": "3", "aae013": "续签通过",
                                    "atb900": f"{FXT['old1']},{FXT['old2']}"}})
    inner = (r or {}).get("doRenewAll", {})
    rec("D1 renewall-save doRenewAll 200", st == 200, f"http={st}")
    o1 = sql(f"SELECT aae100||'|'||atb90r||'|'||coalesce(aae003::text,'N') FROM tc90 WHERE atc900={FXT['old1']}")
    o2 = sql(f"SELECT aae100||'|'||atb90r||'|'||coalesce(aae003::text,'N') FROM tc90 WHERE atc900={FXT['old2']}")
    rec("D2 old1 翻转 aae100='0'/atb90r='5'/aae003=上月(renew aae100='1')",
        o1.split("|")[0] == "0" and o1.split("|")[1] == "5", f"old1={o1!r}")
    rec("D3 old2 保持有效 aae100='1'/atb90r='3'/aae003 null(renew aae100='0')",
        o2 == "1|3|N", f"old2={o2!r}")
    tbrow = sql(f"SELECT atb912||'|'||coalesce(aae013,'')||'|'||coalesce(atb911,'NULL') "
                f"FROM tb91 WHERE atb910={FXT['tb91_22']}")
    rec("D4 tb91 决策落库+atb911 保留", tbrow == "3|续签通过|22", f"tb91={tbrow!r}")

    print(f"\n=== bc180 探针: {len(PASS)} 绿 / {len(FAIL)} 红 ===")
    if FAIL:
        print("失败项:", FAIL)
    cleanup()
    return 1 if FAIL else 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
