#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""w3_norm.py — 269 R-W3·W3 工资域 12 家族双侧 AFTER 快照比对 harness(ddcp257_norm compare_rows)

输入: work/ddcp269/pg_after_w3.json(probe_write_W4 五步法③ dump_after·row_to_json 全列)
      work/ddcp269/ora_after_w3.json(probe_ddcp269_old O 链 ora_after 同列 dump)
口径: R1~R13 沿 ddcp257_norm; R12-M 镜面对自动; 发号域 R1 分表族——
      tc93 预设键族=PG≥1e7 段 vs ORA 探针 2099 段(20990000-20999999);
      FILL tc93=双侧 roster 各自发号(PG≥1e7 段 vs ORA 旧活动段<1e7);
      tc93_bp1=PG 活动 seq vs ORA 探针 2099 段; tc95=PG seq_tc95 1e7 段 vs ORA 探针 2099 段;
      pjgz/td04 新增行=双侧活动发号各发各的; TD04_CONFIRM=显式夹具键 twin 同键等值。
      豁免册逐列对实差开具+旧源实文出处(铁律 10)。
用法: python3 scripts/w3_norm.py [--pg-only 自测(镜像假 ora·管线无害验证)]
输出: work/ddcp269/w3_norm_verdict.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp269"

# 家族→(表, pk 列, date_cols 呈现差容忍列, twin 同键?) — 发号族各自发号=pk 走 R1 域断言
SPECS = {
    "CHECK_HIGH_tc93": ("tc93", ["atc930"], ("aae236", "aae036"), False),
    "CHECK_HIGH_bp1":  ("tc93_bp1", ["id"], (), False),
    "CHECK_LOW_tc93":  ("tc93", ["atc930"], ("aae236", "aae036"), False),
    "CHECK_LOW_bp1":   ("tc93_bp1", ["id"], (), False),
    "SETTLE_tc93":     ("tc93", ["atc930"], ("aae236",), False),
    "PASS_tc93":       ("tc93", ["atc930"], ("aae236", "aae036"), False),
    "FILL_tc93":       ("tc93", ["atc930"], ("aae236", "aae036"), False),
    "FILL_tc95_h":     ("tc95_bp", ["id"], (), False),
    "FILL_tc95_d":     ("tc95_bp", ["id"], (), False),
    "PJGZ_lb1":        ("tc93_pjgz", ["id"], (), False),
    "PJGZ_lb2":        ("tc93_pjgz", ["id"], (), False),
    "TD04_INSERT":     ("td04", ["atd040"], (), False),
    "TD04_CONFIRM":    ("td04", ["atd040"], ("aae136",), True),
}

# ── 发号域断言器(R1·分表族) ──
def _dom_probe(a, b):
    """tc93 预设键族: PG=seq 1e7 段·ORA=探针显式 2099 段(夹具抄改键形制)"""
    try:
        ia, ib = int(float(a)), int(float(b))
        return ia == ib or (ia >= 10 ** 7 and 20990000 <= ib < 21000000)
    except (TypeError, ValueError):
        return False

def _dom_fill(a, b):
    """roster 重建行: 双侧各自发号 PG≥1e7 段 vs ORA 旧活动段(<1e7·267 TB93 迁移课同口径)"""
    try:
        ia, ib = int(float(a)), int(float(b))
        return ia == ib or (ia >= 10 ** 7 and 0 < ib < 10 ** 7)
    except (TypeError, ValueError):
        return False

def _dom_bp1(a, b):
    """tc93_bp1: PG 活动 seq(2.2 万段)·ORA=探针显式 2099 段"""
    try:
        ia, ib = int(float(a)), int(float(b))
        return ia == ib or (ia > 0 and 20990000 <= ib < 21000000)
    except (TypeError, ValueError):
        return False

def _dom_tc95(a, b):
    """tc95_bp: PG=seq_tc95 1e7 段(S11 上传发号 10000040 实锚)·ORA=探针显式 2099 段"""
    try:
        ia, ib = int(float(a)), int(float(b))
        return ia == ib or (ia >= 10 ** 7 and 20990000 <= ib < 21000000)
    except (TypeError, ValueError):
        return False

def _dom_live(a, b):
    """双侧活动发号各发各的(pjgz/td04 新增行): 只断两侧均为正整数"""
    try:
        return int(float(a)) > 0 and int(float(b)) > 0
    except (TypeError, ValueError):
        return False

DOMAINS = {
    "CHECK_HIGH_tc93": _dom_probe, "CHECK_LOW_tc93": _dom_probe, "SETTLE_tc93": _dom_probe,
    "PASS_tc93": _dom_probe, "FILL_tc93": _dom_fill,
    "CHECK_HIGH_bp1": _dom_bp1, "CHECK_LOW_bp1": _dom_bp1,
    "FILL_tc95_h": _dom_tc95, "FILL_tc95_d": _dom_tc95,
    "PJGZ_lb1": _dom_live, "PJGZ_lb2": _dom_live, "TD04_INSERT": _dom_live,
}

# ── 输入面/通道差异豁免册(269 R-W3·两侧 AFTER 实差逐列开具·每列附旧源实文出处) ──
INPUT_DIFF = {
    # 关联列发号域(合同键·tc93 族全适用)
    "atc900": "差异(关联列发号域·镜像 W2 atb910 口径): 合同主键各自侧——PG=seq 发号"
              "(20991664+·seq_offset.sql 新业务键域)/ORA=探针夹具显式键(T9A/T9B=20990967/8"
              "·O00 抄改键形制)·语义同构=同人同合同域(A/B 双合同)",
    # 夹具内容源差(§9 抄改键形制: S=抄业务行内容·O=抄改键+探针标记 override)
    "aab004": "差异(夹具内容源差·非本波写侧): S tb90=业务行 jsonb 抄改(§9 形制·单位名真值"
              " 吉林大学北京吕振羽纪念室)/O tb90=抄改键+override aab004='W3探针单元'(探针"
              "标记)·两侧本波前后恒定(tc93/审核/结算过程均不写 aab004)",
    # R12 写侧通道(260 口径·框架章)
    "baz001": "差异(R12 写侧通道·260 口径): 旧框架 SEQ_SYS_BAZ001 盖章(unieap 框架层"
              " InteractionParameterUtil.java:73 实锚)·新 API proc 通道自有 stamp"
              "(PG baz001=10000525x seq 域)·通道差异非行为差异",
    "baz002": "差异(R12 写侧通道·260 口径): 旧框架 SEQ_SYS_BAZ002 每存必重盖(同上 :73)"
              "·新 API proc 通道自有 stamp(PG baz002=5000600x seq 域)·通道差异",
    # aae036 经办日期(O-only 窗口件/章): 旧端 jsid_aae036_b/e 控件页面 init 自动默认
    # 当日窗(diag_o8b wire 实文 condition="aae036 >= to_date(当日) AND aae036 < to_date(
    # 次日)"·269 TD04_CONFIRM 查询腿实锚)→O 修改腿夹具 aae036=TRUNC(SYSDATE) 落窗; PG
    # 侧 API 面无此窗口件(S 夹具无 aae036 列)·O B 行/FILL 行无章=NULL·通道差异
    "aae036": "差异(O-only 窗口件): 旧框架经办日期查询窗自动默认当日(tddx_cont.jsp "
              "jsid_aae036_b/e sqlopera>=/<+·wire 实文定谳)+交互章面——O 侧部分行有值/"
              "部分 NULL·PG API 通道无此件",
    # aae011 经办人代码(章/预置输入面·方向随族): S 一键编制链创建/提交面盖 aae011='jiaq'
    # (旧 PKG_IMP 全文零章实锚)→CHECK/PASS 族 pg 有值 ora 空; TD04_CONFIRM 族反向=
    # O 修改腿探针 UPDATE 预置 aae011(会话经办人·doQuery1 查询窗需要)而 S API 修改腿无章
    "aae011": "差异(R12 章/输入面·方向随族): S API 面盖 'jiaq' 或 NULL/O 预置或空——"
              "旧 PKG_IMP 全文 grep AAE211/AAE236/AAE011 零命中=过程不盖章·两侧值均系"
              "各自通道输入面非过程写侧"
              "·**271 件⑤翻案勘误(2026-12-09·DbAae211+DbSrc211 双证)**: 「旧不盖章」仅在"
              " PKG_IMP/PKG_工资发放两包体取材面成立——写章者=独立过程 PRC_SALARYCOMPUTE_SH"
              "(user_source 实文 :176-186: UPDATE TC93 SET ATC93P='0',AAE211=PRM_AAE011,"
              "AAE217,AAE236=SYSDATE,AAE219/220/222 WHERE AAE001+ATB930·新 TdWageCases.kt"
              ":148-152 逐列同构=忠实非增量)·.60 生产 TC93 1223649 行 aae211/236 非空率"
              " 96.6% 运行时实证+user_source 全库含 AAE211 对象九件清单在册(scripts/db/"
              "DbSrc211.java)。本条保留=各面输入面差异如实记·语义判读由「增量章」改判「忠实」",
    # bbb001 银行账号(O-only UI 形状: 旧端服务端元数据校验强制·S API 面无此件)
    "bbb001": "差异(O-only UI 保存形状): 旧端服务端元数据校验(-30050 LemisBusinessMgr.validate"
              " 扫非 pk 全 nullable=false)强制 bbb001 非空——生产实锚=2026-04~08 近行"
              "(aae114='1')bbb001 全 19 位银行卡号非空(td04 实扫·57 NULL 行=旧数据/导入通道"
              "产物); O 探针='6222000000000000000' 探针值/S 侧 API 插行无此校验=NULL·通道差异",
    # tddx 确认面七件(O-only: S 侧无确认腿·探针设计)
    "aae114": "差异(O-only 确认面): S 无 tddx 确认腿(探针 S26 修改腿止·S27 清场)·O doConfirm"
              " row.setItemValue aae114='1'+七件(tddx_cont.js doConfirm :57-104 实锚)",
    "aae111": "同 aae114(O-only 确认面·经办人 aae011 同源)",
    "aae117": "同 aae114(O-only 确认面·机构 aae017 同源)",
    "aae136": "同 aae114(O-only 确认面·确认时间=lemis.util.getCurrentDBTime 框架当日)",
    "aae119": "同 aae114(O-only 确认面·aae019 同源)",
    "aae120": "同 aae114(O-only 确认面·aae020 同源)",
    "aae122": "同 aae114(O-only 确认面·aae022 同源)",
}
DEFAULT_MIRROR = {}  # twin/其余家族镜面对自动(两侧同文或未盖)

# tc95 上传族通道差(S=Excel 引擎上传只含模板列·O=SQL 预置全键)
FILL95_EM = {
    "atb930": "差异(通道面): S=Excel 真上传(/import/sys/tc95_bp·模板 53 列无单元键列·"
              "atb930 落 NULL)/O=SQL 预置显式带 atb930(输入面差异非过程差异·"
              "PRC_工资导入提交 :2365-2439 按 ace100 取批不依赖行上 atb930)",
    "aae002": "差异(通道面): 同 atb930——S 上传行 aae002=NULL/O 预置=YM_C·导入提交过程"
              "按批 ace100 域处理·行上 aae002 非过程输入",
}

# PASS_tc93 专用(审核对象不同源·输入面)
PASS_EM = {
    "atc93aa": "差异(输入面): S 审核对象=roster 重建行(atc93aa 初值 0·fill 只写细项 x/k/m)"
               "/O 审核对象=预置 B 行 TC93_B(atc93aa=5000 过 80% UI 门夹具设计"
               "·tddg_dialog_tc93List.js doPass :182-197 门值 1608)·PRC_TC93_PASS 本身不写"
               " atc93aa(PKG_工资发放 :1171-1208 置 atc93p/章+PRC_SALARYCOMPUTE_SH 循环)",
}

# PASS 族输入面整体登记豁免的统一理由(对照表 ID 引用·判据列另验)
PASS_ROW_NOTE = "差异(审核对象异源输入面·整族登记): 本族判据=atc93p '1'→'0' 翻转(PRC_TC93_PASS " \
    ":1171-1208)+章列(aae236/aae036 当日)——审核对象两侧按设计异源(S=roster 重建整行 vs " \
    "O=最小预置 B 行 22 列)→其余全列=夹具填充输入面差异非过程写侧差异"

# CHECK 族 tc93 面专用(O 预置显式值 vs PG roster 初始/fill·输入面)
CHECK_EM = {
    "aae002": "差异(输入面预置): O 月族夹具行显式 aae002=月(209906/209907 预置)·PG roster "
              "重建行费用年月落 NULL(fill 链不写此列)——过程两侧均不写",
    "aae214": "差异(输入面预置): O 预置 aae214='0'(同工协议标志·O00 显式)·PG NULL",
    "atb931": "差异(输入面预置): O 预置结算单元名·PG roster 行不写此列(单元名在 tb93/"
              "aab004 面非 tc93 行内)——过程两侧均不写",
    "atc93c": "差异(输入面预置): O 预置 atc93c=aa-200(细项显式)·PG NULL/初值——CHECK "
              "过程只读 atc93aa 判门(PKG_IMP :5577-5697)不写细项列",
    "atc93k": "同 atc93c(预置细项·CHECK 不写)",
    "atc93l": "同 atc93c(预置细项·CHECK 不写)",
    "atc93m": "同 atc93c(预置细项·CHECK 不写)",
    "atc93x": "差异(输入面预置): O 预置 '0'·PG=6800/500(S roster fill 写细项和)——"
              "CHECK 过程两侧均不写 atc93x(S 侧 x 来自 fill 非过程)",
    "atc93g": "差异(输入面预置): O 预置 '0'(tddb 门④夹具设计·pjgz 过程无依赖实锚)"
              "·PG roster 行 NULL——过程差异已由 SETTLE/结算族另验",
}

# CHECK 族 bp1 面专用(关联键/批次各自发号域)
BP1_EM = {
    "ace100": "差异(关联列发号域): 批次号各自侧——PG=seq 批次发号(1000269x 活动 seq)"
              "/O=探针显式夹具批(20990963/64)·语义同构=同批核对",
    "atc930": "差异(关联列发号域·镜像 atc900 口径): tc93 关联键各自侧(PG=1000065x seq 域"
              "/O=探针显式 20990970/71)·语义同构=同人同月同次核对对象",
    "atc937": "差异(输入面预置): O 预置次号 '1'·PG NULL(bp1 行次号在批次域非行内必填"
              "·CHECK 门槛 atc937='1' 由过程参数域带)",
}

# TD04_INSERT 族(insert 输入面各自通道·15 列)
TD04INS_NOTE = "差异(insert 输入面各自通道·整族登记): 本族判据=两侧各自 INSERT 成功+发号域" \
    "(_dom_live)——S 侧=GRIDS/GRIDS insert 腿显式字段值(255 门① generatedPks 同款·行值=" \
    "夹具族设定 16200/21060/3240/3)/O 侧=UI 全腿(jsid_add→doSelectTc90→PRC_计算补偿金 3 入" \
    " 8 出回填 9300/1.5/13950/3100+必录补件 atd04c/aae002/bbb001)——行内容=各自通道输入面" \
    "非写侧行为差(写侧=INSERT 落表+pk 发号两侧实证)"
TD04INS_COLS = ("aab001", "aac004", "atb90y", "atb930", "atb931", "atc93d", "atc9p4",
                "atd041", "atd043", "atd045", "atd046", "atd049", "atd04a", "atd04b", "atd04c")

# FILL_tc95 族通道差补充(S=Excel 引擎上传·O=SQL 预置+旧导入头行落地)
FILL95_EM.update({
    "a9": "差异(通道面·头行落地方向): S 侧 _h 行带模板头文字('项目')=新导入引擎把 Excel "
          "模板首行落 tc95(sys_import 通道按模板起行配置)/O 预置行无头文字——导入通道"
          "面非 W3 写侧过程差(该通道 e2e_import_sys 51 断言在册)",
    "aac002": "同 a9(S 头行列说明文字'公民身份证号码'·新引擎头行落地面)",
    "aae011": "差异(R12 写侧通道): S=API 面操作者章 'jiaq'/O=旧导入提交不盖 aae011"
              "(PKG_IMP 全文 AAE211/AAE236 同族零章面·框架章=unieap 层 InteractionParameterUtil"
              ".java:73 盖 baz 族非 aae 族)·271 件⑤翻案: 旧侧章写点=独立过程 PRC_SALARYCOMPUTE_SH"
              " user_source :176-186(非两包体内)·新 salaryComputeSh :148 忠实同款——本条=tc95"
              " 上传族行面如实记·非增量章",
    "ace100": "差异(关联列发号域): 批次号各自侧——PG=批次 seq 10002693/O=探针显式夹具批 "
              "20990965·语义同构=同批名册",
    "atc937": "差异(输入面预置): O 预置次号 '1'·S 上传行 NULL(次号由过程参数域带非行内"
              "·PRC_工资导入提交按 ace100 取批)",
})

# FILL_tc95_h 头行文字列(S 模板首行落表 a1..a51='项目')统一登记理由
T95H_NOTE = "差异(通道面·头行文字列): S 侧 _h 行=Excel 模板首行落表(a 列='项目' 头文字)" \
    "/O 预置行同列=细项值——导入引擎头行处理通道差(新引擎按模板起行不跳头·e2e_import_sys " \
    "通道面在册)/旧侧 SQL 预置无头行·非 W3 写侧过程差"
import re as _re
_T95H_PAT = _re.compile(r"^a\d+$")

# FILL_tc93 初始化面: atc93ad——269 波豁免在案(旧 PRC_工资导入提交 NVL 落 0 body :2738
# vs 新 roster NULL); **271 修复批#2 已修**(270 裁定一: TdRosterCases 初始化集补 atc93ad=z)——
# 豁免条目撤册, 复跑真 norm 应以 same 判(两侧=0)实证已修; 若复跑仍 DIFF=回退征兆报指导方。
FILL93_EM = {}

def split_tc95(d, label):
    v = d.pop("FILL_tc95", None)
    if v is None:
        return
    if isinstance(v, list) and len(v) == 2:
        d["FILL_tc95_h"], d["FILL_tc95_d"] = v[0], v[1]
    else:
        raise SystemExit(f"{label} FILL_tc95 行数异常: {type(v).__name__} len={len(v) if isinstance(v, list) else '-'}")

def main():
    from pathlib import Path
    pg = json.load(open(f"{W}/pg_after_w3.json")) if Path(f"{W}/pg_after_w3.json").exists() else {}
    ora = json.load(open(f"{W}/ora_after_w3.json")) if Path(f"{W}/ora_after_w3.json").exists() else {}
    if "--pg-only" in sys.argv:
        ora = json.loads(json.dumps(pg))  # 自测: pg 深拷贝充 ora
        ora = {k: (dict(r) if isinstance(r, dict) else [dict(x) for x in r]) for k, r in ora.items()}
    split_tc95(pg, "PG")
    split_tc95(ora, "ORA")
    out = {"families": [], "verdict": "PASS"}
    rows_map = {}
    for tag, (table, pk, dcols, twin) in SPECS.items():
        prow, orow = pg.get(tag), ora.get(tag)
        if prow is None or orow is None:
            out["families"].append({"family": tag, "table": table, "verdict": "SINGLE_SIDE",
                                    "pg": bool(prow), "ora": bool(orow)})
            out["verdict"] = "SINGLE_SIDE" if out["verdict"] == "PASS" else out["verdict"]
            continue
        rows_map[tag] = (prow, orow)
        em = dict(INPUT_DIFF)
        if tag.startswith("FILL_tc95"):
            em.update(FILL95_EM)
        if tag == "FILL_tc93":
            em.update(FILL93_EM)
        if tag == "FILL_tc95_h":
            # S 模板首行落表: a1..a51 全头文字列('项目'族)统一 T95H_NOTE(动态列扫·行内实际存在的列才登记)
            for c in set(prow) | set(orow):
                if _T95H_PAT.match(c):
                    em.setdefault(c, T95H_NOTE)
        if tag == "PASS_tc93":
            em.update(PASS_EM)
            # 判据列外全列登记豁免(审核对象异源·统一理由 PASS_ROW_NOTE·对照表引用)
            for c in set(prow) | set(orow):
                if c.lower() not in ("atc930", "atc93p", "aae236", "aae036"):
                    em.setdefault(c, PASS_ROW_NOTE)
        if tag in ("CHECK_HIGH_tc93", "CHECK_LOW_tc93"):
            em.update(CHECK_EM)
        if tag in ("CHECK_HIGH_bp1", "CHECK_LOW_bp1"):
            em.update(BP1_EM)
        if tag == "TD04_INSERT":
            em.update({c: TD04INS_NOTE for c in TD04INS_COLS})
        vres = compare_rows(prow, orow, pk_cols=pk, ts_cols=(), date_cols=tuple(dcols),
                            exempt_map=em, mirror_exempt=DEFAULT_MIRROR,
                            domain_check=None if twin else DOMAINS.get(tag, _dom_probe))
        verdict = "PASS" if vres["ndiff"] == 0 else "DIFF"
        out["families"].append({"family": tag, "table": table, "verdict": verdict,
                                "diffs": vres["ndiff"], "cols": vres["verdicts"]})
        if verdict == "DIFF":
            out["verdict"] = "DIFF"
    if "--pg-only" in sys.argv:
        out["mode"] = "pg-only-mirror-selftest"
        vjson = f"{W}/w3_norm_verdict_pgonly.json"  # 自测落独立文件·不覆盖真跑 verdict
    else:
        vjson = f"{W}/w3_norm_verdict.json"
    json.dump(out, open(vjson, "w"), ensure_ascii=False, indent=1, default=str)
    for f in out["families"]:
        print(f"{f['verdict']:12s} {f['family']:18s} diffs={f.get('diffs', '-')}")
        if f.get("diffs"):
            prow, orow = rows_map.get(f["family"], ({}, {}))
            for v in f["cols"]:
                if v["verdict"] == "diff":
                    c = v["col"]
                    print(f"    DIFF {c}: pg={prow.get(c)!r} ora={orow.get(c)!r} "
                          f"{v.get('detail', '')[:100]}")
    print("VERDICT", out["verdict"], "->", vjson.replace(W + "/", "work/ddcp269/"))
    sys.exit(0 if out["verdict"] == "PASS" else 1)

if __name__ == "__main__":
    main()
