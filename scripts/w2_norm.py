#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""w2_norm.py — 267 R-W2·W2 A 层八家族双侧 AFTER 快照比对 harness(ddcp257_norm compare_rows)

输入: work/ddcp267/pg_after_w2.json(probe_write_W3 五步法③ dump_after·row_to_json 全列)
      work/ddcp267/ora_after_w2.json(probe_ddcp267_old O 链同列 dump)
口径: R1~R13 沿 ddcp257_norm; 镜面对 R12-M 自动(tb91/tb90 bae/aae 章跨面配对·两侧同文);
      发号域 R1 分表族(tb90 新行=PG≥1e7 vs ORA 旧段; tb91=PG≥5e7 段 vs ORA 旧段——
      scripts/db/seq_offset.sql 外推口径); 豁免册逐列对实差开具+旧源实文出处。
用法: python3 scripts/w2_norm.py [--pg-only 自测(镜像假 ora·管线无害验证)]
输出: work/ddcp267/w2_norm_verdict.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp267"

# 家族→(表, pk 列, date_cols 呈现差容忍列, twin 同键?) — 发号族各自发号=pk 走 R1 域断言
SPECS = {
    "TDAB_xq_new_tb90": ("tb90", ["atb900"], ("atb905", "atb906"), False),
    "TDAB_xq_tb91":     ("tb91", ["atb910"], (), False),
    "TDAB_xq_fix":      ("tb90", ["atb900"], (), True),
    "TDAB_zz_tb91":     ("tb91", ["atb910"], (), False),
    "TDAB_zz_fix":      ("tb90", ["atb900"], ("atb90u",), True),
    "HZ_tc90_pass":     ("tc90", ["atc900"], (), True),
    "HZ_tc90_next":     ("tc90", ["atc900"], (), True),
    "AZBA_ac01":        ("ac01", ["aac001"], ("aac006",), True),
}

def _dom_std(a, b):
    """tb90 新行发号域: PG≥1e7 段(seq_offset 新业务键)·ORA 旧段(6 万段)"""
    try:
        ia, ib = int(float(a)), int(float(b))
        return ia == ib or (ia >= 10 ** 7 and 0 < ib < 10 ** 7)
    except (TypeError, ValueError):
        return False

def _dom_tb91(a, b):
    """tb91 发号域: PG 5e7 段(seq_offset 外推 seq 域)·ORA 旧段(2 千万段)"""
    try:
        ia, ib = int(float(a)), int(float(b))
        return ia == ib or (ia >= 5 * 10 ** 7 and 0 < ib < 5 * 10 ** 7)
    except (TypeError, ValueError):
        return False

DOMAINS = {"TDAB_xq_new_tb90": _dom_std, "TDAB_xq_tb91": _dom_tb91, "TDAB_zz_tb91": _dom_tb91}

# ── 输入面/通道差异豁免册(267 R-W2·两侧 AFTER 实差逐列开具·每列附旧源实文出处) ──
INPUT_DIFF = {
    # tb90 新协议行(xq_new): 月段序号+⑧族必录补录
    "atb903": "差异(月段序号): 两侧各自 max+1 双库行集独立(旧 tdab_dialog_xq.js:384 HQL"
              " to_char(sysdate,'yyyyMM')||lpad(nvl(max(substr(atb903,7))+1,1),4,'0') from TB90"
              " 实锚·新 TdaProtocolCases.nextAtb903 同款 SQL)·PG=2026120554/ORA=2026120550 各自序",
    "atb907": "差异⑧(必录补录): 旧 UI DateTextBox 必录(本波 detailValidate 实证)·探针补真形状"
              "标记值 2026-12-01·S API 预置 NULL(tb90Store_xq.ds.js atb907 nullable=false 实锚)",
    "aaa021": "差异⑧ 同 atb907(参保所属地·旧 UI 必录·-30050 [参保所属地]不可为空同族)·"
              "探针补'吉林省长春市'(ORA tb90 61896 真形状行实扫)·S NULL",
    "aab301": "差异⑧ 同 atb907(所在地区划 12 位)·探针补 220100000000(真形状行)·S NULL",
    "aab311": "差异⑧ 同 atb907(户籍区划)·探针补 220100000000·S NULL",
    "aab321": "差异⑧ 同 atb907(区划 321)·探针补 220100000000·S NULL",
    "atb90aa": "差异⑧ 同 atb907(代发情况·doChangeAtb90y tdab_dialog_xq.js:202-214 实锚"
               " atb90y='1'→setRequired(true) widget 级 required≠ds 元数据 nullable=true)"
               "·探针补'01'(tb90 真形状分布 559 行主流实查)·S NULL·**已裁已修(271: xq 弹窗补"
               " atb90y/atb90aa 编辑件+联动禁用+tdbContinue 前置必录)**·探针 API 面载荷不变豁免保留",
    "atb90ab": "差异⑧ 同 atb907(工资发放日)·探针补 15·S NULL",
    "atb90ac": "差异⑧ 同 atb907(是否已签垫付协议)·探针补'02'(真形状行)·S NULL",
    "atb90ad": "差异⑧ 同 atb907(结算方式)·探针补'1'·S NULL",
    "atb90d": "差异⑧ 同 atb907(五险 flag 族 d)·探针补'0'·S NULL",
    "atb90e": "差异⑧ 同 atb907(五险 flag 族 e)·探针补'0'·S NULL",
    "atb90f": "差异⑧ 同 atb907(五险 flag 族 f)·探针补'0'·S NULL",
    "atb90g": "差异⑧ 同 atb907(五险 flag 族 g)·探针补'0'·S NULL",
    "atb90h": "差异⑧ 同 atb907(五险 flag 族 h)·探针补'0'·S NULL",
    "atb90i": "差异⑧ 同 atb907(五险 flag 族 i)·探针补'0'·S NULL",
    "atb90j": "差异⑧ 同 atb907(五险 flag 族 j)·探针补'0'·S NULL",
    "atb90a": "差异⑧(xq_new): 旧 UI 服务费月标准必录·探针补 2099 标记·S 预置 0(夹具行源值)"
              "——zz_fix/HZ 面 atb90a 同值 scale 差归 R5 不在此列",
    "atb90b": "差异⑧ 同 atb90a(代收管理服务费·探针补 2099·S 预置 0)",
    # tb91 '12' 行(xq_tb91)
    "atb91z": "差异(新旧关联列): 指向各自侧新协议号(PG→10000020/ORA→61958·伴随 pk 域差)"
              "·语义同构(旧 doConfirm 回调关联+新 continueAgreement tb91.atb91z=tb90new.atb900)",
    # atb910 关联列(tb90 行上的 tb91 主键引用·xq_new/zz_fix 两面同语义)
    "atb910": "差异(关联列发号域): atb910=TB91 主键引用各自侧发号(PG 5e7 段 5000082x/"
              "ORA 旧段 271525xx·seq_offset 口径)·语义同构(旧 doConfirm 回调回填+新"
              " continueAgreement tb90new.atb910=tb91.atb910·zz 两段第二段回填同)",
    # tb91 '14' 行(zz_tb91)
    "aab004": "差异(载入腿预置): 旧 doQuery 预置公司名入 tb91 行(tdab_dialog_zz.js doQuery"
              " tb91 addRow 实锚)·新 openZz payload 不带 aab004",
    "atb913": "差异(文案时间部分): 旧嵌日期'于2026-12-09'(tdab_dialog_zz.js doChangeAtb913"
              " 日期格式实锚)·新嵌完整时间戳'于2026-12-09T00:15:27'(approval.js 同名函数"
              " 用 atb90u ISO 串)·文案拼接格式差·业务语义同(单位+时点+终/中止派遣协议请审核)",
    # 夹具行 58202(xq_fix/zz_fix)
    "atb90v": "差异⑥(已裁已修 271): 旧 zz dialog atb90v 解除原因必录(tb90Store_zz.ds.js"
              " nullable=false 4 列实锚+本波 O2c detailValidate 拒空实证)·探针补标记文案"
              "·S API 空串直写无校验=**271 修复批 tdbTerminate 已前置必录门(文案"
              "「[终/中止解除原因]校验未通过」照旧)**·探针 API 面载荷不变豁免保留=服务级不加严",
    # 框架章族(R12 写侧通道差异·260 口径)
    "bae036": "差异(R12 写侧通道): 旧框架层交互保存自动盖 bae036=DB 当日(bae 章第六件"
              "·tdad_dialog_xinqsh resetForm BAE 六件同源)·新 operBae 五件无 bae036"
              "(api.js:74 实锚)·本波 O 清场已还原夹具行·AFTER 快照=保存时点章如实记"
              "·**271 修复批账注(268 课采认): 本条列入 #15 盖章镜像账+#14 BAZ 账同族"
              "(docs/ui-parity/05-writekey-census.md 271 节)——框架章=旧框架行为, 新侧"
              " API 面操作者六件由载荷携带(operBae/nowLocal), 语义账注不改代码**",
    "baz001": "差异(R12 写侧通道·260 口径): 旧框架 SEQ_SYS_BAZ001 盖章(新行 INSERT 框架层)"
              "·新 API 无框架层不盖",
    "baz002": "差异(R12 写侧通道·260 口径): 旧框架 SEQ_SYS_BAZ002 盖章(每存必重盖)·新侧不盖;"
              "夹具行两侧存量值各自历史(PG='1'/ORA=10281xxx·非本波写侧)",
    # azba 面(AZBA_ac01)
    "aae00c": "差异⑧(azba 必录墙·已裁已修 271): 旧 UI 手机号 aae00c 必录(azba_cont.jsp:127 desc 实锚"
              "·本波 detailValidate [手机号]校验未通过 mbox 实证)·探针补 14054 真形状值"
              "·S API 单件 aae005 放行=**271 修复批 query.js azbaSave 已前置五件必录门**"
              "·探针 API 面载荷不变豁免保留=服务级不加严",
    "cab299": "差异⑧ 同 aae00c(现户籍所在地 az/b/a ac01Store.ds.js :176 label 实文·271 文案表照旧"
              "·探针补 220100000000·S 不写)",
    "aac013": "差异⑧ 同 aae00c(招工性质 azba_cont.jsp:389 字典件·271 已修)·探针补'2'(ac01 14054 实查)·S 不写",
    "aae00p": "差异⑧ 同 aae00c(用工性质 azba_cont.jsp:395 字典件·271 已修)·探针补'1'·S 不写",
    "aae00r": "差异⑧ 同 aae00c(是否海外人员 azba_cont.jsp:401 字典件·271 已修)·探针补'0'·S 不写",
}

# tb90 新行镜面对锚对登记豁免(旧框架盖 aae 章·新侧 continueAgreement 不盖 bae=无框架层)
XQ_NEW_MIRROR = {
    "MIRROR aae017↔bae017": "R12 写侧通道(260 baz002 同族): 旧框架 INSERT 盖 aae 章·新侧"
                            " continueAgreement 不盖 bae(无框架层)·候裁=新侧可补 operBae",
    "MIRROR aae020↔bae020": "同 aae017 登记",
    "MIRROR aae022↔bae022": "同 aae017 登记",
}
DEFAULT_MIRROR = {}  # twin/其余家族镜面对自动(两侧同文或未盖)

def main():
    from pathlib import Path
    pg = json.load(open(f"{W}/pg_after_w2.json")) if Path(f"{W}/pg_after_w2.json").exists() else {}
    ora = json.load(open(f"{W}/ora_after_w2.json")) if Path(f"{W}/ora_after_w2.json").exists() else {}
    if "--pg-only" in sys.argv:
        ora = {k: dict(v) for k, v in pg.items()}  # 自测: pg 镜像充 ora
    out = {"families": [], "verdict": "PASS"}
    for tag, (table, pk, dcols, twin) in SPECS.items():
        prow, orow = pg.get(tag), ora.get(tag)
        if prow is None or orow is None:
            out["families"].append({"family": tag, "table": table, "verdict": "SINGLE_SIDE",
                                    "pg": bool(prow), "ora": bool(orow)})
            out["verdict"] = "SINGLE_SIDE" if out["verdict"] == "PASS" else out["verdict"]
            continue
        em = dict(INPUT_DIFF)
        # 夹具行 atb903 存量差异(逐家族登记避免跨表误伤)
        if tag in ("TDAB_xq_fix", "TDAB_zz_fix"):
            em["atb903"] = ("差异(存量行值·非本波写侧): PG 夹具行 58202.atb903='2026120553'"
                            "·ORA 夹具行 NULL·两侧本波前后恒定(xq/zz 保存均不写夹具行 atb903"
                            "——旧 REQ Update 只写载荷列·新 continueAgreement 只置 atb90p)")
        vres = compare_rows(prow, orow, pk_cols=pk, ts_cols=(), date_cols=tuple(dcols),
                            exempt_map=em,
                            mirror_exempt=XQ_NEW_MIRROR if tag == "TDAB_xq_new_tb90" else DEFAULT_MIRROR,
                            domain_check=None if twin else DOMAINS.get(tag, _dom_std))
        verdict = "PASS" if vres["ndiff"] == 0 else "DIFF"
        out["families"].append({"family": tag, "table": table, "verdict": verdict,
                                "diffs": vres["ndiff"], "cols": vres["verdicts"]})
        if verdict == "DIFF":
            out["verdict"] = "DIFF"
    if "--pg-only" in sys.argv:
        out["mode"] = "pg-only-mirror-selftest"
    json.dump(out, open(f"{W}/w2_norm_verdict.json", "w"), ensure_ascii=False, indent=1, default=str)
    for f in out["families"]:
        print(f"{f['verdict']:12s} {f['family']:18s} diffs={f.get('diffs', '-')}")
        if f.get("diffs"):
            for v in f["cols"]:
                if v["verdict"] == "diff":
                    print(f"    DIFF {v['col']}: {v.get('detail', '')[:120]}")
    print("VERDICT", out["verdict"], "-> work/ddcp267/w2_norm_verdict.json")
    sys.exit(0 if out["verdict"] == "PASS" else 1)

if __name__ == "__main__":
    main()
