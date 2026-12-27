package com.jlrc.rcpq.web

/**
 * 540 批 M22 转译正本·68bcefbd(tdcae #10 情况说明·公积金补缴情况报告)报表定义转译数据。
 * 来源 = CCRCPQU33.UNIEAP_REPORT_DEFINE PKID=68bcefbd-cd26-4e71-ae65-095904877ed1
 * (定义 XML dump 26,181B = work/ddcp540/68bcefbd_report_define.xml·布局模型=5 行 6 列
 * 全 68pt·CMP 基准 = work/ddcp540/bjsm_A_browser.html 10,161B(202609 省级 户头1 实拍
 * 「2026年12月补19人，共计8270元。」rs/hj 与 Oracle 直查双点互洽) +
 * bjsm_B_202612_browser.html(202612 市级 rs=23 hj=22380 互洽)·8091 重放 M22 全渲染)。
 * 调用面锚(旧页 tdcae_cont.js, 读不受限): doPrint1(:67-79)connect jsid_print1 活态(:45)
 * 「情况说明」·无门·y/m/d=unieap.dateFormat(lemis.util.getCurrentDBTime())服务器 DB 时间
 * ·para=&aaa030&aaa100&aae002(表单实值, 空选=空串)+window.open 直开。
 *
 * 与既有五支(bdeb/efe/10f/0d2/788/02c4)的异构要素(逐条申报, 回执 540 对照表):
 * 1. 纯静态文本报告: 五行带全部静态(零扩展带/零行门/零数据网格); 主格 cs=6 全覆盖,
 *    被覆盖格(L2-6)RDL 全属性缺席(与 0d2 部分属性面不同)=无记录位可编, 不编码
 *    (emitRow cs 跨距循环天然跳过·引擎覆盖格不渲染同形)。
 * 2. 全定义无边框属性(Border T/R/B/L 全缺席)·旧产物 u_r01-04 类零 border 规则实拍互洽
 *    → 全格 "0000"。
 * 3. Row3 Extend=1: 正文自动换行承载(旧产物 u_r03 word-break:break-word 实拍); 新=行高
 *    195pt+长文自溢承载(引擎 Extend 在 HTML 面无独立属性产物); Row4 Extend=0 旁证。
 * 4. ds1=TO_CHAR(COUNT(1)) RS, TO_CHAR(SUM(ABP007)) HJ FROM TC9U_BP01 WHERE AAE002=$AAE002
 *    AND AAA030=$AAA030 AND AAA100=$AAA100(聚合恒单行): abp007 varchar 列型(psql 实拍)
 *    → sum(nullif(abp007,'')::numeric)(空串→NULL 同 Oracle 空串语义)+normVal 剥尾零
 *    (285 ds9/492 ds2 先例·TO_CHAR 裸 number 剥尾零同形·实拍 8270/22380 无小数);
 *    空/缺年月户头参: Oracle `AAE002=`(空)=NULL 比较恒假 0 行 → PG 绑 NULL 同形
 *    (count=0·hj null→渲染空串)。
 * 5. ds2=select aa030,aaa031 from aa03 where AAA030 = $AAA030(字段两枚, 版面引用 AAA031;
 *    引擎取值=数据集首行语义 → LIMIT 1 同形)。
 * 6. $y/$m/$d 参数引用 = single["params"] 伪行承载(492 renderGzbSyb 同形); 旧时基=服务器
 *    DB 时间(lemis.util.getCurrentDBTime)→新=浏览器本地时点(api.YMD 同族·承时基差异申报)。
 * 7. 转译规则同五支: FontStyle '1'=bold(Row1); HoriAlign 1=center/2=right/0·缺席=left;
 *    VertAlign 1=center/缺席=top(Row3 缺席·产物 u_r03 va-top 实拍互洽); FontSize 全带显式。
 */
object ReportPilotBjsmLayout {

    /** 6 列(定义 Width 原值 68pt 全列在册) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "68", null),
        ReportPilotLayout.ColDef(2, "68", null),
        ReportPilotLayout.ColDef(3, "68", null),
        ReportPilotLayout.ColDef(4, "68", null),
        ReportPilotLayout.ColDef(5, "68", null),
        ReportPilotLayout.ColDef(6, "68", null),
    )

    /** 5 行带 5 主格(l/cs/rs/值·表达式/fmt/ha/va/fs/bold/边框 TLRB('1'=on)·indent) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // 行1: 标题「情况说明」(FST=1 bold·居中/居中·20pt·55pt)
            ReportPilotLayout.CellDef(1, 6, 1, "情况说明", null, "1", "1", "20", "1", "0000"),
        ),
        2 to listOf(
            // 行2: 抬头(全角冒号 verbatim·left/center·14pt·45pt)
            ReportPilotLayout.CellDef(1, 6, 1, "长春市住房公积金管理中心朝阳分中心：",
                null, "0", "1", "14", "0", "0000"),
        ),
        3 to listOf(
            // 行3: 正文(表达式 verbatim·前导 4 空格字面量在册(旧产物 &nbsp;×4 实拍)·
            // Extend=1·left/缺席=top·14pt·195pt)
            ReportPilotLayout.CellDef(1, 6, 1,
                "='    由于我公司部分员工未及时转入我公司，本月转入后做启封业务并补缴以前" +
                "月份金额进行统一补缴，'+\$y+'年'+\$m+'月补'+select( 'ds1', 'RS')+'人，共计'" +
                "+select( 'ds1', 'HJ')+'元。'",
                null, "0", null, "14", "0", "0000"),
        ),
        4 to listOf(
            // 行4: 署名(ds2 AAA031=险金户头名称·right/center·14pt·Extend=0·45pt)
            ReportPilotLayout.CellDef(1, 6, 1, "=select( 'ds2', 'AAA031')",
                null, "2", "1", "14", "0", "0000"),
        ),
        5 to listOf(
            // 行5: 落款($y/$m/$d 串接 verbatim·right/center·14pt·45pt)
            ReportPilotLayout.CellDef(1, 6, 1, "=\$y+'年'+\$m+'月'+\$d+'日'",
                null, "2", "1", "14", "0", "0000"),
        ),
    )

    /** 行高(定义 Height pt 全带在册) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        1 to "55", 2 to "45", 3 to "195", 4 to "45", 5 to "45")
}
