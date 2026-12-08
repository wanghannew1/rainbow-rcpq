#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ddcp257_norm.py — 257 两库对拍·归一规则核心 R1~R13 (桥 50e815c §四 verbatim 实现)
纯函数模块·不依赖 DB; 自测: python3 ddcp257_norm.py (批内断言全过即 PASS)
对拍器(probe_ddcp_257)两侧行转TSV后调 compare_rows 出逐列三态判定(同/豁免/异)。
异列三分法归宿由调用方按三分法登记(缺陷候选/口径差异/规则缺陷), 本模块只产判定+规则号。"""

import re
from datetime import datetime, date

# ── 规则号常量(报告逐列引用) ──
R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13 = \
    "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9", "R10", "R11", "R12", "R13"

# 审计列族(R6 豁免·aae019 族) — 注意 aae011/bae011=经办人属 R12 角色敏感列不入此集合
AUDIT_COLS = {"aae013", "aae017", "aae019", "aae020", "aae022",
              "bae013", "bae017", "bae019", "bae020", "bae022"}

# R12 角色敏感列(两侧同角色账号下应等; 难同源键申报后豁免)
ROLE_COLS = {"aae011", "bae011"}

def is_audit_col(col):
    c = col.lower()
    return c in AUDIT_COLS or any(c.startswith(p) for p in ("aae036", "bae036"))

# ── 原子归一 ──
def norm_null(v):
    """R4: Oracle '' ≡ NULL — TSV 读侧空串归 None。"""
    if v is None: return None
    if isinstance(v, str) and v.strip() == "": return None
    return v

def norm_num(v):
    """R5: 数值尾零放宽 — '16200.00'≡'16200'≡16200.0; 非数值原样返回(None 透传)。"""
    v = norm_null(v)
    if v is None: return None
    if isinstance(v, (int, float)): return float(v)
    s = str(v).strip()
    try: return float(s)
    except ValueError: return v

def norm_code(v):
    """R7: 代码列修剪空格+大小写归一。"""
    v = norm_null(v)
    if isinstance(v, str): return v.strip().upper()
    return v

def norm_ts_day(v):
    """R3 后半: 时间戳归到日。接受 datetime/date/常见文本。"""
    v = norm_null(v)
    if v is None: return None
    if isinstance(v, datetime): return v.date().isoformat()
    if isinstance(v, date): return v.isoformat()
    s = str(v).strip()
    m = re.match(r"^(\d{4}-\d{2}-\d{2})", s)
    if m: return m.group(1)
    m = re.match(r"^(\d{4})/(\d{2})/(\d{2})", s)
    if m: return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    return s

def norm_date_exact(v):
    """R3 前半: 业务日期精确等(YYYY-MM-DD 归一, 不许时刻差)。"""
    return norm_ts_day(v)

# ── 列级判定 ──
def col_verdict(col, a, b, *, calc=False, ts_col=False, code_col=False, date_col=False):
    """单列三态: ("same"|, 规则号) / ("exempt", 规则号, 理由) / ("diff", None)。
    calc=True 的列(R2 计算值)要求严格等(先 R5 数值归一)。"""
    a2, b2 = norm_null(a), norm_null(b)
    if a2 is None and b2 is None:
        return ("same", R4)
    lc = col.lower()
    if is_audit_col(lc):
        if lc in AUDIT_COLS and lc not in ("aae036", "bae036"):
            return ("exempt", R6, "审计列族")
        # 时间戳族: 归到日比(R3), 归后等=same(R3), 不等=exempt-R6(时间戳时钟差·非业务)
        if norm_ts_day(a2) == norm_ts_day(b2):
            return ("same", R3)
        return ("exempt", R6, "审计时间戳族归日仍异=时钟差")
    if lc in ROLE_COLS:
        # R12: 同角色下应等 — 交由调用方两侧账号一致性前置; 归一大小写比
        if norm_code(a2) == norm_code(b2):
            return ("same", R12)
        return ("diff", None)
    if code_col:
        if norm_code(a2) == norm_code(b2):
            return ("same", R7)
        return ("diff", None)
    if ts_col:
        if norm_ts_day(a2) == norm_ts_day(b2):
            return ("same", R3)
        return ("diff", None)
    if date_col:
        if norm_date_exact(a2) == norm_date_exact(b2):
            return ("same", R3)
        return ("diff", None)
    # R2 计算值 / 一般值: 数值面 R5 归一后等; 日期文本 R3; 其余字面
    na, nb = norm_num(a2), norm_num(b2)
    if isinstance(na, float) and isinstance(nb, float):
        return ("same", R5) if na == nb else (("same", R2),) [0:0] or _r2_or_diff(na == nb, calc)
    if a2 == b2:
        return ("same", R2 if calc else "literal")
    return ("diff", None)

def _r2_or_diff(eq, calc):
    return ("same", R2) if eq else ("diff", None)

# ── 行级对拍 ──
def compare_rows(a_row, b_row, *, pk_cols, calc_cols=(), ts_cols=(), code_cols=(),
                 date_cols=(), exempt_map=None, domain_check=None):
    """a_row/b_row: dict(列->值)。返回逐列判定清单+行结论。
    domain_check: fn(pk_dict)->bool — R1 主键域断言(两侧发号机制不同属预期,
      twin 模式同 PK 时退化为相等检查)。"""
    exempt_map = exempt_map or {}
    cols = sorted(set(a_row) | set(b_row))
    verdicts, ndiff = [], 0
    for c in cols:
        in_a, in_b = c in a_row, c in b_row
        if not in_a or not in_b:
            # 异列三分法口径: 单侧缺列=R9 触面差异候选(调用方登记, 不在本层判败)
            verdicts.append({"col": c, "verdict": "one-sided", "rule": R9,
                             "detail": "a" if in_a else "b"})
            continue
        if c.lower() in {p.lower() for p in pk_cols}:
            # R1: 主键列豁免逐值比对, 做域断言
            ok = domain_check(a_row[c], b_row[c]) if domain_check else (norm_num(a_row[c]) == norm_num(b_row[c]))
            verdicts.append({"col": c, "verdict": "same" if ok else "diff", "rule": R1,
                             "detail": f"pk domain_check={ok}"})
            if not ok: ndiff += 1
            continue
        em = exempt_map.get(c) or exempt_map.get(c.lower())
        v = col_verdict(c, a_row[c], b_row[c],
                        calc=c.lower() in {x.lower() for x in calc_cols},
                        ts_col=c.lower() in {x.lower() for x in ts_cols},
                        code_col=c.lower() in {x.lower() for x in code_cols},
                        date_col=c.lower() in {x.lower() for x in date_cols})
        if em:
            verdicts.append({"col": c, "verdict": "exempt", "rule": em, "detail": "登记豁免(对照表 ID 引用)"})
            continue
        verdicts.append({"col": c, "verdict": v[0], "rule": v[1],
                         "detail": (v[2] if len(v) > 2 else "")})
        if v[0] == "diff": ndiff += 1
    return {"verdicts": verdicts, "ndiff": ndiff,
            "row": "PASS" if ndiff == 0 else "DIFF"}

# ── 自测(批内断言) ──
if __name__ == "__main__":
    fails = []
    def chk(name, cond):
        if not cond: fails.append(name)
        print(("PASS " if cond else "FAIL ") + name)

    # R4 ''≡NULL
    chk("R4 empty==None", norm_null("") is None and norm_null("  ") is None and norm_null(None) is None)
    # R5 尾零放宽
    chk("R5 tail-zero", norm_num("16200.00") == norm_num("16200") == 16200.0)
    chk("R5 non-num passthru", norm_num("abc") == "abc")
    # R3 时间戳归日
    chk("R3 ts->day", norm_ts_day("2026-12-08 13:41:22") == "2026-12-08")
    chk("R3 slash date", norm_ts_day("2026/12/08") == "2026-12-08")
    # R7 代码列
    chk("R7 code trim", norm_code(" 1 ") == norm_code("1") == "1")
    # 判定面
    r = compare_rows(
        {"atd040": "1450", "atd041": "16200.00", "atd043": "21061", "atd044": "1年1个月",
         "aae036": "2026-12-08 14:00:00", "aae011": "jiaq", "atc900": "2099"},
        {"atd040": "1450", "atd041": "16200", "atd043": "21061.0", "atd044": "1年1个月",
         "aae036": "2026-12-08 09:30:00", "aae011": "JIAQ"},
        pk_cols=("atd040",), calc_cols=("atd041",), ts_cols=(), code_cols=("atc900",))
    chk("row PASS (R5+R3+R6+R12)", r["row"] == "PASS" and r["ndiff"] == 0)
    rules = {v["col"]: v["rule"] for v in r["verdicts"]}
    chk("rule tags", rules["atd041"] == R5 and rules["aae036"] == R3 and rules["aae011"] == R12)
    # 差异面: 计算值不等=diff(R2 面)
    r2 = compare_rows({"a": "100"}, {"a": "200"}, pk_cols=(), calc_cols=("a",))
    chk("R2 calc diff", r2["row"] == "DIFF")
    # 登记豁免面(exempt_map 引 ID)
    r3 = compare_rows({"x": "1", "y": "2"}, {"x": "9", "y": "2"}, pk_cols=(),
                      exempt_map={"x": "A18"})
    chk("exempt by ID", r3["row"] == "PASS" and r3["verdicts"][0]["rule"] == "A18")
    # R9 单侧列=one-sided 不判败只记档
    r4 = compare_rows({"a": "1", "only_pg": "x"}, {"a": "1"}, pk_cols=())
    chk("R9 one-sided", any(v["verdict"] == "one-sided" and v["rule"] == R9 for v in r4["verdicts"])
        and r4["row"] == "PASS")

    print("NORM SELFTEST:", "PASS" if not fails else f"FAIL {fails}")
    raise SystemExit(0 if not fails else 1)
