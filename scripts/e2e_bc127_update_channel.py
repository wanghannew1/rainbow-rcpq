#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桥单 20261204-127 T1 update 通道双险修复 e2e.
面: 交互网关 POST /interaction/{code} 标准保存通道(UpdateExecutor)三面——
  §1 容忍面: 查询腿序列化形状 "yyyy-MM-ddTHH:mm:ss.SSS+08:00"(回执 124 §五.1 毒源,
     work/app120.log:25517 栈链 TB90["atb906"])整行回传不再 500——WbJacksonConfig 容忍
     deserializer 覆写 jsr310(实体普查 906 LocalDate+414 LocalDateTime, 零 Date/LocalTime);
  §2 整批回滚: 失败路径(撞型乱串/约束溢出)整批回滚 DB 指纹不变——根修=
     UpdateExecutor.execute @Transactional(rollbackFor=Exception)(updateValue 抛
     InvalidFormatException 系 checked IOException, 默认规则只盖 RuntimeException →
     checked 穿透代理时事务照常 COMMIT, commit 时 flush 半行落库=500 前部分提交;
     修复前 E1 实测: 单行 {atb90r:'7', atb906:'+08:00 串'} → HTTP 500 且 atb90r='7' 持久化);
  §3 错误面: GatewayErrorAdvice -30002(撞型, 定位字段)/-30003(约束冲突) 400 JSON,
     不再 Boot 默认 {"status":500,"error":"Internal Server Error"}。
旧两请求序贯流(tdae saveDlg3=旧 DC saveWithOther 面)为 124 验收 §四.6 已裁定的传输形状
有意差异, 不在本波改动面(每请求内整体回滚已成立)。
夹具带 209975xxx(tb90 两行, 与 bc120/209972xxx bc121/209973xxx 错开); 探毕清场自检。
单跑不与回归并行(067 课)。"""
import json
import subprocess
import sys
import urllib.request
import urllib.error
from urllib.parse import quote

PG = "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq"
BASE = "http://localhost:8080"
CODE = "REQ-tdae_dialog_qxcl-tb90Store-Save"
QCODE = "REQ-tdae_dialog_qxcl-tb90Store-Q"
A, B = 209975001, 209975002
BAND = (209975000, 209975999)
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
    try:
        with urllib.request.urlopen(BASE + path) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, {}


def post(code, body):
    req = urllib.request.Request(BASE + "/interaction/" + quote(code, safe=""),
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, {}


def setup():
    sql(f"DELETE FROM tb90 WHERE atb900 BETWEEN {BAND[0]} AND {BAND[1]}")
    # aab001 NOT NULL: 借真行户头(与业务数据无写接触, 夹具行仅本带段)
    sql(f"""INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb90r, atb905, atb906, atb907)
         SELECT {A}, aab001, '桥单127夹具A', 'ATB903X', '3', '2026-01-04', '2026-01-05', '2026-01-06'
         FROM tb90 WHERE aab001 IS NOT NULL LIMIT 1""")
    sql(f"""INSERT INTO tb90 (atb900, aab001, aab004, atb903, atb90r, atb906)
         SELECT {B}, aab001, '桥单127夹具B', 'ATB903X', '3', '2026-01-05'
         FROM tb90 WHERE aab001 IS NOT NULL LIMIT 1""")


def cleanup():
    sql(f"DELETE FROM tb90 WHERE atb900 BETWEEN {BAND[0]} AND {BAND[1]}")


def fingerprint():
    return sql("SELECT coalesce(string_agg(concat_ws('|', atb900, atb90r, atb905, atb906, "
               "atb907, aae036, atb90a), ' ; ' ORDER BY atb900), 'EMPTY') FROM tb90 "
               f"WHERE atb900 BETWEEN {BAND[0]} AND {BAND[1]}")


def main():
    setup()
    print("== §0 毒源面: 查询腿产出 +08:00 形状(124 §五.1 毒源链首环, 形状不动)")
    st, q = get("/interaction/" + quote(QCODE, safe="") + "?store=tb90Store&atb900=" + str(A))
    row = (q.get("rows") or [{}])[0] if isinstance(q, dict) else {}
    rec("§0.1 查询腿 200", st == 200, f"status={st}")
    rec("§0.2 atb906 序列化=+08:00 形状(毒源形状在册)",
        row.get("atb906") == "2026-01-05T00:00:00.000+08:00", repr(row.get("atb906")))

    print("== §1 容忍面: +08:00 串整行回传不再 500(E1 场景, 修复前=500 且半行落库)")
    st, b = post(CODE, {"rows": [{"atb900": A, "atb90r": "7",
                                  "atb906": "2026-01-05T00:00:00.000+08:00"}]})
    rec("§1.1 HTTP 200(修复前 500)", st == 200, f"status={st} body={b}")
    rec("§1.2 updated=1", b.get("updated") == 1, str(b.get("updated")))
    rec("§1.3 atb90r='7' 落行", sql(f"SELECT atb90r FROM tb90 WHERE atb900={A}") == "7")
    rec("§1.4 atb906 值语义不变(2026-01-05)",
        sql(f"SELECT atb906::text FROM tb90 WHERE atb900={A}") == "2026-01-05 00:00:00")
    st, b = post(CODE, {"rows": [{"atb900": A,
                                  "aae036": "2026-01-05T08:30:00.000+08:00"}]})
    rec("§1.5 LocalDateTime 撞 offset 串 200", st == 200, f"status={st}")
    rec("§1.6 aae036 东八区墙钟 08:30",
        sql(f"SELECT aae036::text FROM tb90 WHERE atb900={A}") == "2026-01-05 08:30:00",
        sql(f"SELECT aae036::text FROM tb90 WHERE atb900={A}"))
    st, q = get("/interaction/" + quote(QCODE, safe="") + "?store=tb90Store&atb900=" + str(A))
    full = (q.get("rows") or [{}])[0]
    st, b = post(CODE, {"rows": [dict(full, atb90r="6")]})  # 整行回传(全列 echo)+覆盖一列
    rec("§1.7 查询腿整行 echo 回传 200(通道契约闭环)", st == 200 and b.get("updated") == 1,
        f"status={st} body={b}")
    rec("§1.8 整行 echo 后 atb906 不漂移",
        sql(f"SELECT atb906::text FROM tb90 WHERE atb900={A}") == "2026-01-05 00:00:00")

    print("== §2 整批回滚: 好行+乱串行同批, 好行不得落库(修复前默认规则会 COMMIT 半批)")
    fp0 = fingerprint()
    st, b = post(CODE, {"rows": [{"atb900": B, "atb90r": "8"},
                                 {"atb900": A, "atb906": "NOT-A-DATE"}]})
    rec("§2.1 HTTP 400 非 500", st == 400, f"status={st}")
    rec("§2.2 错误面 code=-30002", b.get("code") == -30002, str(b))
    rec("§2.3 错误面定位字段 atb906", "atb906" in str(b.get("error")), str(b.get("error")))
    rec("§2.4 DB 指纹前后不变(整批回滚)", fingerprint() == fp0, fingerprint())
    rec("§2.5 好行 atb90r 未被写(B 仍 '3')", sql(f"SELECT atb90r FROM tb90 WHERE atb900={B}") == "3")

    print("== §3 约束失败回滚(numeric(12,2) 溢出, 桥单'FK/类型错'类真实失败)")
    fp1 = fingerprint()
    st, b = post(CODE, {"rows": [{"atb900": B, "atb90a": "999999999999.99"}]})
    rec("§3.1 HTTP 400 非 500", st == 400, f"status={st}")
    rec("§3.2 错误面 code=-30003", b.get("code") == -30003, str(b))
    rec("§3.3 DB 指纹前后不变(溢出回滚)", fingerprint() == fp1)
    st, b = post(CODE, {"rows": [{"atb900": B, "atb90r": "9"},
                                 {"atb900": A, "atb90a": "999999999999.99"}]})
    rec("§3.4 好行+溢出行同批 400", st == 400, f"status={st}")
    rec("§3.5 同批好行 atb90r 未落库(B 仍 '3')", sql(f"SELECT atb90r FROM tb90 WHERE atb900={B}") == "3")
    rec("§3.6 DB 指纹前后不变", fingerprint() == fp1)

    print("== §4 错误面清晰度与旧通道不回归")
    st, b = post(CODE, {"rows": [{"atb900": 209975999, "atb90r": "1"}]})
    rec("§4.1 行不存在仍走 -30001 通道内错误(非 500)",
        st == 200 and b.get("code") == -30001, f"status={st} body={b}")
    rec("§4.2 Internal Server Error 默认体绝迹",
        all("Internal Server Error" not in str(x) for x in [b]))
    st, b = post(CODE, {"rows": []})
    rec("§4.3 空 rows=零计数 no-op(既有契约, 非 500)",
        st == 200 and b.get("inserted") == 0 and b.get("updated") == 0, str(b))

    print("== 清场")
    cleanup()
    left = sql(f"SELECT count(*) FROM tb90 WHERE atb900 BETWEEN {BAND[0]} AND {BAND[1]}")
    rec("清场零残留", left == "0", f"left={left}")

    print(f"\n== 结果: PASS {len(PASS)} / FAIL {len(FAIL)}")
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
