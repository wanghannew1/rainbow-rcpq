#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""w1_norm.py — 263 R-W1·W1 22 键双侧 AFTER 快照比对 harness(ddcp257_norm compare_rows)

输入: work/ddcp263/pg_after_w1.json(probe_write_W2 五步法③ dump_after·row_to_json 全列)
      work/ddcp263/ora_after_w1.json(probe_ddcp263_old O 链同列 dump·待 8091 cookie)
口径: R1~R13 沿 ddcp257_norm; 豁免沿 260(baz 族两侧各自发号=exempt_map/操作者 R12/
      R12-M 镜面对六对自动/审计列族回退 R6); TJ1A.FKEY 方案 A=32hex 同形必过(本表族无
      fkey 列·防御留验证面在 FKEY32 自测)。TDGJ/AZAA/AZAB=同键存量行(twin·pk 相等断言)。
用法: python3 scripts/w1_norm.py [--pg-only 自测(镜像假 ora·管线无害验证)]
输出: work/ddcp263/w1_norm_verdict.json
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddcp257_norm import compare_rows

W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp263"

# 键族→(参照表, pk 列, ts 列, twin 同键?) — 新增族两侧各自发号=pk 走 R1 域; twin=同键必等
SPECS = {
    "TDGB_new": ("aa94", ["aaa940"], [], False),
    "TDGC_new": ("aa95", ["aaa950"], [], False),
    "TDGG_new": ("aa98", ["id"], [], False),
    "TDGH_new": ("aa99", ["aaa990"], [], False),
    "TDGI_new": ("aa99", ["aaa990"], [], False),
    "TDGJ_mod": ("aa03", ["aaa030"], [], True),
    "AZAA_mod": ("ab01", ["aab001"], [], True),
    "AZAB_mod": ("ab01", ["aab001"], [], True),
}
BAZ_EXEMPT = {"baz001": "两侧各自发号(260 口径 baz 族·SEQ_SYS_BAZ001 双库独立)",
              "baz002": "两侧各自发号(260 口径 baz 族·SEQ_SYS_BAZ002 双库独立)"}
# 输入面差异豁免册(263 R-W1·O 链真点考据定谳·每列附旧源实文出处)——O 侧走真 UI 校验面
# (必录/字典/flag 列强制有值)·S 侧走 API 直写(无元数据校验)=写侧通道差异·非语义差
INPUT_DIFF = {
    "aaa943": "差异: 旧 UI ComboBox 预置'0'(可否补结 flag·aa10 AAA943 字典'0'不可补结/'1'可"
              "补结实锚·旧 UI 录 0.16 即[可否补结]数据过长 wire -30050 证)·S API 该列 NULL 无 flag 语义",
    "aaa100": "差异: 旧 UI 属地树必录(tdgb/tdgc dialog aaa100 输入件·aaa101 注入 nullable=false "
              "wire -30050 [属地]不可为空证)·S API 未传属地",
    "aaa101": "差异: TDGB=旧 UI 属地名注入(吉林省长春市)·TDGC=S 侧标记串 wcp251tdgc(非属地语义)"
              "·同列两族语义不同源各记",
    "aaa946": "差异④: 旧 dialog 日期件 prec=6 必录(unieap NumberTextBox prec=6·946/947 required"
              " wire 证)·探针录 D6 窗 300101/301231·S API NULL",
    "aaa947": "差异④ 同 aaa946",
    "aaa987": "差异④ 同 aaa946(tdgg 987/988 必录)",
    "aaa988": "差异④ 同 aaa946",
    "aaa996": "差异④ 同 aaa946(tdgh 996/997 必录)",
    "aaa997": "差异④ 同 aaa946",
    "aaa952": "差异⑤: 旧 tdgc dialog 无 aaa952 输入件(JSP 实锚·旧侧 NULL)·S 侧写'1'",
    "aaa993": "差异⑥: 旧 UI 必录女超龄(td/g/i aa99Store.ds.js nullable=false label「女超龄年龄"
              "（周岁）」实文·文案=[label]校验未通过)·S API NULL 无校验=**已裁已修(271 修复批: "
              "approval.js GRIDS.tdgi required+saveG UI 前置)**·API 直击面保留豁免=服务级不加严有意差异",
    "aaa994": "差异⑥ 同 aaa993(男超龄·ds.js nullable=false·271 已修 UI 层)",
    "aaa995": "差异⑥ 同 aaa993(退休提醒·ds.js nullable=false·271 已修 UI 层)",
    "aaa033": "差异⑦: 旧 aa03 行编辑必录公积金账号(aa03Store.ds.js nullable=false·mbox [公积金"
              "账号]校验未通过 wire 证·夹具行原 NULL)·S API 空''直写无校验=**已裁已修(271: "
              "GRIDS.tdgj required+saveG 前置)**·API 直击面保留豁免",
    "aab301": "差异⑪: 旧侧 POJODS validate 四列必录(ab01Store.ds.js nullable=false 实锚: 所在地区划/"
              "单位性质/经济类型/地址·run17 NULL 即 -30050 实证)·O 保留 unit21 克隆真值·S ''空串"
              "·已裁已修(271: AB_REQUIRED+abRequiredCheck UI 前置·文案「[所在地区划]数据不可为空」照旧)·API 直击面保留豁免",
    "aab019": "差异⑪ 同 aab301(单位性质·271 已修 UI 层)",
    "aab020": "差异⑪ 同 aab301(经济类型·271 已修 UI 层)",
    "aae006": "差异⑪ 同 aab301(地址·271 已修 UI 层)",
    "aab00a": "差异⑨: 旧侧 POJODS validate aab00a 单位编号必录(run10 wire -30050 [单位编号]数据"
              "不可为空实锚)·探针填 20991299 数字标记(兼过旧 UI regex+唯一性 HQL)·S ''(PG 空串)"
              "·已裁已修(271: 必录门+azaaAab00aGates regex/唯一性/协议门 UI 前置·azaa_cont.js :384-409 逐字)·API 直击面保留豁免",
    "id": "差异⑩: 旧侧 Update 服务端按树 id SELECT INTO(run11 wire -30032 ORA-01403 实锚)→克隆带"
          "树节点 id/ordernum(45 字 wcp263aznode 形状·parentid=unit21 父)·S 侧三列 NULL",
    "parentid": "差异⑩ 同 id",
    "ordernum": "差异⑩ 同 id",
    "aaa983": "差异⑧: 旧 tdgg dialog widget 级 required(最低比例%·run9 反证: 空值 detailValidate "
              "拒·ds 元数据 nullable=true 但 JSP 件强制)·S API NULL",
    "aaa984": "差异⑧ 同 aaa983(最高比例%)",
    "aaa985": "差异⑧ 同 aaa983(最低缴费基数)",
    "aaa986": "差异⑧ 同 aaa983(最高缴费基数)",
}

def _pk_domain(a, b):
    """R1 域断言(非 twin 家族两侧各自发号): PG 新侧 1e7 段起(seq_offset 抬段口径·CLAUDE.md
    同步节)·ORA 旧侧旧段。pg_after 值=a·ora_after 值=b。"""
    try:
        ia, ib = int(float(a)), int(float(b))
        # 等值支=镜像自测(--pg-only a==b 双 1e7 段)安全面·真 twin 走 twin=None 不经此
        return ia == ib or (ia >= 10 ** 7 and 0 < ib < 10 ** 7)
    except (TypeError, ValueError):
        return False

def main():
    from pathlib import Path
    pg = json.load(open(f"{W}/pg_after_w1.json")) if Path(f"{W}/pg_after_w1.json").exists() else {}
    ora = json.load(open(f"{W}/ora_after_w1.json")) if Path(f"{W}/ora_after_w1.json").exists() else {}
    if "--pg-only" in sys.argv:
        ora = {k: dict(v) for k, v in pg.items()}  # 自测: pg 镜像充 ora
    out = {"families": [], "verdict": "PASS"}
    for tag, (table, pk, ts, twin) in SPECS.items():
        prow, orow = pg.get(tag), ora.get(tag)
        if prow is None or orow is None:
            out["families"].append({"family": tag, "table": table, "verdict": "SINGLE_SIDE",
                                    "pg": bool(prow), "ora": bool(orow)})
            out["verdict"] = "SINGLE_SIDE" if out["verdict"] == "PASS" else out["verdict"]
            continue
        vres = compare_rows(prow, orow, pk_cols=pk, ts_cols=tuple(ts),
                            exempt_map=dict(BAZ_EXEMPT, **INPUT_DIFF),
                            domain_check=None if twin else _pk_domain)
        verdict = "PASS" if vres["ndiff"] == 0 else "DIFF"
        out["families"].append({"family": tag, "table": table, "verdict": verdict,
                                "diffs": vres["ndiff"], "cols": vres["verdicts"]})
        if verdict == "DIFF":
            out["verdict"] = "DIFF"
    if "--pg-only" in sys.argv:
        out["mode"] = "pg-only-mirror-selftest"
    json.dump(out, open(f"{W}/w1_norm_verdict.json", "w"), ensure_ascii=False, indent=1, default=str)
    for f in out["families"]:
        print(f"{f['verdict']:12s} {f['family']:10s} diffs={f.get('diffs', '-')}")
    print("VERDICT", out["verdict"], "-> work/ddcp263/w1_norm_verdict.json")
    sys.exit(0 if out["verdict"] == "PASS" else 1)

if __name__ == "__main__":
    main()
