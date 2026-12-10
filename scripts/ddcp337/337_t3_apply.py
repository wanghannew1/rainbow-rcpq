# -*- coding: utf-8 -*-
"""337 批 T3 册面随动机械施加(04-gap 10 处+00-总表 1+I085 册 §十+audit.js 行号勘正 2)
严格 count==1 断言·任一失配即 ABORT 不落盘。先例形制定谳(333/335 diff 实证):
§二小节 N/主表 166/合计行 174 摘池不动(只改 (a)/候验配比+追加 bracket); §一/§六 cell 逐批 -1。
"""
import pathlib, sys

GAP = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
TOT = pathlib.Path("docs/ui-parity/00-总表.md")
REG = pathlib.Path("docs/ui-parity/I085-tdae.md")
JS = pathlib.Path("rcpq-web/src/main/resources/static/js/pages/audit.js")

P5_SUM = "I085 P5 tdae 四弹窗取消提交腿 4 键整面"
P5_DET = "〔铁律8 列改造首批＝tb90/tb91/tb92 bae_void 逻辑删＋PRC_取消协议续签 0 命中→首移植＋取消X 禁用态转活·probe337 15/15＋ui337 11/11 双层实弹"

edits = {
    GAP: [
        # E1 §一 I085 行尾 2→1
        ("错吸第九例〕） | 2 |", "错吸第九例〕） | 1 |"),
        # E2 §二 I085 节头(N 恒 3·(a) 1→0+候验 2→3+337 bracket 追加)
        ("### I085-tdae（3 行：(a) 1＋已实施候验 2〔299 批 P7 摘池·回执 300〕〔335 批 P6 摘池·回执 336〕；199 批立档；①3＋②1 已接面不立档）",
         "### I085-tdae（3 行：(a) 0＋已实施候验 3〔299 批 P7 摘池·回执 300〕〔335 批 P6 摘池·回执 336〕〔**337 批 P5 摘池·回执 338＝四弹窗取消提交腿 4 键整面〔铁律8 列改造首批＋PRC_取消协议续签 首移植〕取消X 禁用态转活·probe337 15/15＋ui337 11/11 双层实弹·单 337 预期恰合**〕；199 批立档；①3＋②1 已接面不立档）"),
        # E3 P5 行 状态+处置格((a)→已实施候验·摘池注记)
        ("| I085 ③.9 P5 | (a) | 界面件池·强件（补面须铁律8 原生逻辑删改造·随行，不进 §五） |",
         "| I085 ③.9 P5 | (a)→**已实施候验**（337 批回执 338：四腿全落地＝qxcl/bgcl/zzcl 三 Cancel REQ〔interaction 特征路由 tdaeService〕＋xqcl 走 /proc PRC_取消协议续签〔0 命中实锚→首移植·包体 :965-989 逐句·vx.errMsg :349 支死如实申报不搬〕＋铁律8 列改造首批＝tb90/tb91/tb92 bae_void 逻辑删〔DDL=337_ddl_bae_void.sql·写面唯一入口 TdaeCancelCases〕＋取消X 禁用态转活＋四 confirm 文案 verbatim＋等价面三断〔查询不见=bae_void='0' 固定过滤＋物理行 COUNT 不减＋值域正确〕·probe337 15/15＋ui337 11/11 双层实弹） | 界面件池·强件 |"),
        # E4 §三(a) cell 337 bracket 前插
        ("| (a) 待补 | **158**〔**335 批 0 动",
         "| (a) 待补 | **158**〔**337 批 0 动＝实施摘池不动总数（299 先例·唯勘正/结案动总数·本批系实施）＝pending 62→61·已实施 96→97＝" + P5_SUM + P5_DET + "·单 337 预期恰合·回执 338〕**〕〔**335 批 0 动"),
        # E5 界面件池 分池头 48→47+337 bracket
        ("｜界面件池 48〔**335 批补钉",
         "｜界面件池 47〔**337 批 -1 实施摘池＝48→47＝" + P5_SUM + "·回执 338**〕〔**335 批补钉"),
        # E6 铁律8 节 分池头 62→61(活头实数+五段和实数随动+337 bracket·335 括注留史)
        ("｜铁律8 节 2＝62〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 5＋界面件池 48＋铁律8 节 2＝62＝pending（**335 批补钉",
         "｜铁律8 节 2＝61〔五段和=报表引擎池 6＋查询面池 1＋后端过程池 5＋界面件池 47＋铁律8 节 2＝61＝pending（**337 批 -1 一步到位＝62→61·界面件池 48→47·回执 338**）（**335 批补钉"),
        # E7 headline 62→61+337 bracket
        ("## 四 分池排波（a 类 62 pending 行）〔**335 批 -1 实施摘池＝63→62",
         "## 四 分池排波（a 类 61 pending 行）〔**337 批 -1 实施摘池＝62→61＝" + P5_SUM + P5_DET + "〕·已实施 96→97·(a) 158 恒·单 337 预期恰合·回执 338**〕〔**335 批 -1 实施摘池＝63→62"),
        # E8 池④节头 48→47+337 bracket
        ("### 池④ 界面件池（48 行〔**335 批 -1 实施摘池＝49→48",
         "### 池④ 界面件池（47 行〔**337 批 -1 实施摘池＝48→47＝" + P5_SUM + "〔强 11→10·弱 37 恒·未标 0 恒·单 337 预期恰合·回执 338〕**〕〔**335 批 -1 实施摘池＝49→48"),
        # E9 强弱合计 11/48→10/47+337 bracket
        ("：**强 11＋弱 37＋未标 0＝48 行**〔**335 批 -1 实施摘池＝I085 P6",
         "：**强 10＋弱 37＋未标 0＝47 行**〔**337 批 -1 实施摘池＝I085 P5〔强 11→10·池④ 48→47·五段和 6+1+5+47+2=61 互恰·单 337 预期恰合·回执 338〕**〔**335 批 -1 实施摘池＝I085 P6"),
        # E10 §六 I085 pending 2→1
        ("| I085 | 3（④3＝P5/P6/P7；199 批立档；①3＋②1 已接面不立档·⑥死组申报不占行） | 2〔**335 批 P6 实施摘池·回执 336**〕 | — |",
         "| I085 | 3（④3＝P5/P6/P7；199 批立档；①3＋②1 已接面不立档·⑥死组申报不占行） | 1〔**337 批 P5 实施摘池·回执 338**〕〔335 批 P6 实施摘池·回执 336〕 | — |"),
    ],
    TOT: [
        # 00-总表 I085 cell 尾=337 已实施候验 bracket 替换 ④真缺口余句(旧句成史移入括注)
        ("取消X 置禁用态＝P5 腿挂账 tip·probe335 20/20＋ui335 12/12 双层实弹·回执 336·摘池注记见 I085 ③.9/04 册 §二；④真缺口余＝四弹窗取消腿 4 键·PRC_取消协议续签 0 命中未移植〕",
         "取消X 置禁用态＝P5 腿挂账 tip·probe335 20/20＋ui335 12/12 双层实弹·回执 336·摘池注记见 I085 ③.9/04 册 §二〕×取消腿 4 键整面＝**337 批已实施候验**〔取消X 禁用态转活＋四 confirm verbatim＋qxcl/bgcl/zzcl 三 Cancel REQ 走 interaction 特征路由＋xqcl 走 /proc PRC_取消协议续签 首移植〔0 命中实锚→包体 :965-989 逐句·vx.errMsg :349 支死不搬如实申报〕＋铁律8 列改造首批＝物理 DELETE→bae_void 逻辑删〔tb90/tb91/tb92·v_tc90_tb91 三支过滤〕＋等价面三断〔原「④真缺口余＝四弹窗取消腿 4 键·PRC_取消协议续签 0 命中未移植」本批清零〕·probe337 15/15＋ui337 11/11 双层实弹·回执 338·摘池注记见 I085 ③.9/04 册 §二〕"),
    ],
    JS: [
        # zzcl 行号锚勘正 :16-17→:14-15(kanA 实录 [4aR] 实文 :14-15·勿删史注记)
        ("zzcl atb90u/v 静态必录(js :16-17 setRequired)恒臂",
         "zzcl atb90u/v 静态必录(js :14-15 setRequired·337 勘正=原注 :16-17 行号误·勿删史)恒臂"),
        ("atb90u/v setRequired js:16-17 必录",
         "atb90u/v setRequired js:14-15 必录(337 勘正=原注 js:16-17 行号误·勿删史)"),
    ],
}

for path, pairs in edits.items():
    txt = path.read_text(encoding="utf-8")
    for i, (old, new) in enumerate(pairs):
        n = txt.count(old)
        if n != 1:
            print(f"ABORT: {path.name} edit#{i + 1} count={n} (预期 1) :: {old[:60]}...")
            sys.exit(1)
        txt = txt.replace(old, new)
        print(f"OK {path.name} edit#{i + 1}")
    path.write_text(txt, encoding="utf-8")

# I085 册 §十实施备案追加(§九后=文件尾)
reg_txt = REG.read_text(encoding="utf-8")
if "## 十、实施备案（337 批" in reg_txt:
    print("ABORT: §十已存在"); sys.exit(1)
REG.write_text(reg_txt.rstrip("\n") + """

## 十、实施备案（337 批·池④波 14·回执 338）

- **定谳**：P5 四弹窗取消提交腿 4 键整面落地＝取消X 禁用态转活（335 批 :disabled=true 反转）＋cancelDlg3（ElMessageBox.confirm 四文案 verbatim→key12 走 api.proc PKG_人才派遣.PRC_取消协议续签/qxcl/bgcl/zzcl 走三 Cancel REQ〔interaction 特征路由 spec.bean endsWith tdaeService〕→成功静默关窗+load3＝旧 setReturn(1)+close 无成功文案同形）；铁律8 列改造首批＝物理 DELETE→bae_void varchar(3) NOT NULL DEFAULT '0' 逻辑删（tb90/tb91/tb92·DDL=scripts/ddcp337/337_ddl_bae_void.sql·写面唯一入口 TdaeCancelCases·PG11+ 快速默认既有行零重写·基线 930/103578/277 零变）＋xa-metadata tb91Store_grid 增列＋v_tc90_tb91 三支 WHERE tb91.bae_void='0'（SELECT 列清单零改动·行集 no-op 97964 恒）＋tdae 主查询 load3 固定参数 bae_void:"0"。
- **旧源锚**（勘A 实录 work/ddcp337/337_kanA_p5_src.log＋PRC 包体 dump 337_old_cancel_src.log）：qxcl doCancel :346-364/xqcl doCancel :332-359（:349 vx.errMsg 未定义=支死·不搬如实申报）/bgcl doCancel :180-199（:175 旧注释「取消新签」系旧侧误书·实为取消变更·维持登记）/zzcl doCancel :74-104（:81-91 八字段置 null+三标志逐字·:14-15 setRequired 微漂勘正=audit.js 原注 :16-17 行号误·勿删史）；PRC_取消协议续签 包体 :965-989 逐句（:972 SELECT INTO→:974 删续签新行→:976 TB93 回迁→:978-980 旧协议复活→:982 删审核单→:984-987 NO_DATA_FOUND「未获取到审核信息」）；四 confirm 文案=旧 jsp/doCancel 亲读（qxcl:348/xqcl:334/bgcl:182/zzcl:76）；**xqcl PRC 旧库 0 命中实锚**（337_kanA_p5_src.log [6]）＝移植取材唯包体实文·申报形照 333 先例。
- **申报形**（业务逻辑对照口径）：①物理删→逻辑删＝铁律8 列改造**有意差异**（等价面三断=查询不见＋COUNT 不减＋值域正确·probe EQ1/EQ2/EQ3+ui U5 双层实证）；②恢复腿逐字忠实＝bgcl tb90.atb90r='3'（协议行不 void）＋zzcl 八字段 null+atb90r='3'+aae100='1'+atb90p='1'＋xqcl 四步（旧协议 r='3'/p='1'/a100='1'+TB93 回迁）；③取消成功无文案＝旧 setReturn(1)+close 同形忠实；④vx.errMsg :349 报错支死不搬＝新侧 errMsg 正常透出（如实申报）；⑤TB90 ghost 挂账＝qxcl void 协议行在协议管理族 TB90 查询面/弹窗直连 Q 面（无 bae_void 过滤）仍可见＝列改造清单未完成项候后续波次（probe D1 申报腿·网格行不可达=等价成立）；⑥同步面口径＝UPSERT 列清单=Oracle 列（无 bae_void→同步行标记不被复位·OracleSyncJob.kt :432-435/:512-514 实锚）＋delSql=dedupeKey 域限定；⑦audit target=null（cancel body 无 atc900/aae002·detail 前段含 atb910 可溯=如实申报）。
- **T2 双层实弹**：probe337 15/15 run2（S0 四域 900033700-900033999 带定界重入自清＋夹具 9e8 显式键零序列消耗＋净区三闸 tdae 适配=域键值级硬断言〔闸1 键全落带/闸2 POST body 域键∈夹具字面/闸3 audit 上下文 aae011=900000931〕＋W1-W4 四腿值级＋W2N NDF 负支 verbatim 零写＋EQ1 逐行对带/不带 bae_void＋EQ2 COUNT 不减＋EQ3 值域+control＋VW 视图 no-op＋D1 直连面申报＋AU delta=proc+2/int×3 各+1＋SX＋S9 SWEEP 全零+seq 账平 audit+5）；ui337 11/11 run1（playwright 真点击：U0 深链接 4 行＋U1a dismiss 负支零 POST＋U1b qxcl 弹窗关+行消失+psql void＋U2 xqcl proc 通路四步 psql＋U3 bgcl 恢复腿 r='3'|void='0'＋U4 zzcl 八字段 NULL＋U5 等价面终态 0 行/COUNT 不减＋U12 console 零 pageerror＋S9 audit 留痕窗=3×interaction+1×proc·seq audit+4）。
- **接线冒烟先例**（337_wiring_smoke.log·如实记）：tb93 主键列=atb930 非 atc930（取材课·猜错 HINT 指正）＋tb90 夹具须带 aab001（NOT NULL 无默认·information_schema 全查=337_notnull_probe.log 四表 NOT NULL 集在册）。
- **自产物注类**（329 规范）：probe337/ui337/337_t3_apply/337_v3_checks 四脚本＋337_ddl_bae_void.sql/337_view_rebuild.sql＝类 2 落 scripts/ddcp337/；盘档（337_probe/337_ui/337_kanA_p5_src/337_old_cancel_src/337_wiring_smoke/337_trajectory/337_ledger/337_seq_lineage 等）＝类 1 落 work/ddcp337/（gitignore）；映射面空。
- **恒行**：audit 行留痕不清场（probe +5〔含 run1 3+冒烟 3 前例〕·ui +4 如实累计）；零真域写面（全部写面=夹具 9e8 显式键域·旧侧测试数据行写改删放行域）；**本批 DDL 面＝仅 rainbow_rcpq 新库 schema**（RCPQ_TEST/旧库/部署树零 DDL·边界铁线）；column_comments.sql 追加 bae_void 三列注释段（重建库复原）；凭据零字面量（PGPASSWORD env 不入 git）；rainbowpq 仓零写。
- **复测指引**：`python3 scripts/ddcp337/probe337.py`（stdout·run2 15/15 权威档 work/ddcp337/337_probe.log）；`python3 scripts/ddcp337/ui337.py`（run1 11/11 权威档 work/ddcp337/337_ui.log；前置=app 进程含本批 jar＋psql 夹具自清幂等）。
""")
print("OK I085-tdae.md §十追加")
print("== 337_t3_apply ALL DONE")
