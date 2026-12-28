package com.jlrc.rcpq.web

/**
 * 单551 C27 M22 转译正本·e984ac68(tdhy 基数调整转款/ybzkmx_gs_sheng_bj)定义转译。
 * 来源 = 旧库 UNIEAP_REPORT_DEFINE PKID=e984ac68-21cc-4dac-b0f0-c86bfe562ee3(定义 dump
 * work/ddcp551/report_define_e984ac68.xml·74771B EXACT MATCH·与单541 独立 dump
 * work/ddcp541/report_define_e984ac68.xml md5 e2bd8fd1 双拍同串互证·逐格底稿
 * rdx_layout_extract_e984ac68.txt Property 键值形解析)。
 * 调用面锚(tdhy_cont.js, 读不受限): doTab11Print1 :1775-1794 活态(:236 connect
 * btn_tab11_print1·三门「请先录入业务年月」(:1779 无标点)/「请先选择区划名称」(:1783
 * 无标点)/「请先选择险金户头名称!」(:1787 半角叹号)·tab_gongs 三域 jsid_tab_gongs_
 * aaa030/aae002/aaa020→window.open Report-ResultAction.do?reportId=e984ac68…&aaa030&
 * aae002&aaa020&atj000="2" 字面量(:1790)直开无 PRC 前置)。邻键 doTab11Print :1753
 * (cfc84eb3·无 atj000)=541 ZK gongs 叶已承载——本键=邻键分立(doTab11Print1·带
 * atj000="2"=基数调整数据源), 541 注「e984ac68 基数调整不搬」=当时票外记录·本票面
 * C27 令=搬(翻案依据=票面令优先·先前注释系本票不涉记录非定谳禁令)。
 *
 * 结构: ColGroup 7 列(两隐列 col1 w5/col5 宽缺·双 gate="!"=548 col1 单隐形之双列版)
 * ·9 行带(动态标题带(R1-L2 cs6 rs2 ds3)/写死标题 quirk(R1-L3)/单位带(R3)/表头两行
 * (R4-R5·rs2 五主格)/扩展数据带(R6·ds1 逐行)/合计带(R7·ds2)/签注带(R8 H100)/空带(R9)
 * ·Parameters 四参 aaa030/aae002/aaa020/atj000 Required=false 亲读)。
 *
 * 与 548 c1bd90e4 同模板族的异构要素+quirk 申报(回执 609 对照表):
 * 1. ⭐写死标题 quirk verbatim 照录: R1C3=「市医保substr(aae002,1,4)年(substr(aae002,5,2)
 *    月医疗保险明细」——省工伤基数调整报表却写死市医保明细标题(括号未闭合原样)=模板
 *    复制残留, 旧产物照显=新端同面(与 548 写死值四处同族·申报件)。
 * 2. ⭐动态标题带 R1C2 cs6 rs2=select('ds3','AAE002')·ds3=「'省工伤'||substr(AAE002,1,4)
 *    ||'年'||add_months(to_date(aae002,'YYYY-MM'),1) 的 MM||'月补缴明细'」——真标题带,
 *    与写死 quirk 同页并存(旧产物两标题同显)。add_months→PG 区间加法转译(541 shengyib
 *    标题族 B 同族=PG 严格形有意差异); rownum='1'→LIMIT 1(547 GZB 02c4dbaa 裁定⑩族)。
 * 3. ds2 sum(TO_CHAR(col)) 九列: Oracle TO_CHAR 后 sum=隐式回数(quirk)→PG 严格形
 *    sum(col)::text 同义转译申报; 网格仅引四列(ATJ0B2/BBA004/ATJ0B6/ATJ0B5)·其余五列
 *    (BAA002/ATB90T/BBA005/DAA001/ATJ0B5 系)无引用格照录在 SQL(定义域宽·548 ds1 同形)。
 * 4. 扩展带 R6: L1 主元 ext1=select('ds1','ATB930')(select 单值取首行·非逐行 get·548
 *    R6C1 同形)·L2-L7 =get('ds1',…)(逐行扩展·XH 序号/ATB931 所属单位/ATJ0F2 已参保
 *    人数/BBA004 大病险/ATJ0F6 滞纳金/ATJ0F5 缴费合计)。ds1 select 十二列 verbatim
 *    (BAA002/BBA002/ATB90T/BBA005/DAA001 五列无引用格照录)。扩展带缺席=无框(548 两分
 *    规则·R6 全行 lm 扩展族)·其余行缺席=有框。
 * 5. R6C4(L4) 全边框缺席(lmtrue)→0000·与 548 R6 边框族机械直译同法。
 * 6. 表头两行 rs2 五主格(R4 L2/L3/L5/L6/L7)+R5 伴随格(L2/L3 被覆盖=occupied 吸收·
 *    边框照录不进产物·548 KDoc 6 同法); R5 子头四格(人数/大病险/滞纳金/缴费合计)bold1。
 * 7. R8 签注带 H100: L2 cs4 领导审批带(四空隙 verbatim 空格串·escapePreserveSpace
 *    →&nbsp; 引擎同形)+L6 cs2 制表人='制表人：'+select('ds3','AAE019')·L7 ext1(lmtrue
 *    伴随格·单行 ds3 恒一实例=普通空格转译·548 R3C10 同族)。
 * 8. ColGroup col5 宽缺席+Visible=false→gate="!"·宽 null=引擎缺省 45pt(vis 收缩列不进
 *    宽和·col1 同); col6 宽缺席 Visible 缺席=可见·宽 null=45pt 近似(548 申报 4 同法)。
 * 9. R1/R2/R9 无 Height=引擎缺省 15pt(492/547/548 同族·ROW_HEIGHTS 只列在册行)。
 *
 * 数据集(ds SQL verbatim=dump·PG 翻写在 ReportPilotController.renderTdhyJstk):
 * ds1=tj0f 十二列 where aaa030=$aaa030 and aaa020=$aaa020 and aae002=$aae002 and
 *     atj000=$atj000 order by xh;
 * ds2=tj0f 九列 sum(TO_CHAR(col)) 同 where(PG= sum(col)::text);
 * ds3=tj0f '省工伤'||substr||年||add_months MM||月补缴明细 AAE002,AAE019 同 where+
 *     rownum='1'(→LIMIT 1·quirk 2);
 * ds4=aa03 aaa031 where aaa030=$aaa030。
 */
object ReportPilotTdhyLayout {

    /** 7 列(col1/col5=! 恒隐·col5/col6 宽缺=引擎缺省 45pt·548 申报 4 同法) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", "!"),
        ReportPilotLayout.ColDef(2, "45", null),
        ReportPilotLayout.ColDef(3, "380", null),
        ReportPilotLayout.ColDef(4, "60", null),
        ReportPilotLayout.ColDef(5, null, "!"),
        ReportPilotLayout.ColDef(6, null, null),
        ReportPilotLayout.ColDef(7, "60", null),
    )

    /** 9 行带(l/cs/rs/值·fmt/ha/va/fs/bold/边框 TLRB(两分规则: 显式 0='0'·显式 2^36='1'
     *  ·普通行缺席='1'·扩展带 R6 缺席='0'·见 KDoc 4/5)) */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // Row1 缺省高: 动态标题带(c2 cs=6 rs2 ds3 fs12 bold1)+写死市医保标题 quirk(c3)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 6, 2, "=select( 'ds3', 'AAE002')", null, "1", "1", "12", "1", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, "市医保substr(aae002,1,4)年(substr(aae002,5,2)月医疗保险明细",
                null, "1", "1", "12", "1", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        2 to listOf(
            // Row2 缺省高: 动态标题纵延(c2 rs2 占据)+c3/c4 显式三边框+c5/c6 缺席普通格
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        3 to listOf(
            // Row3 H18: 单位带(c2 单位：+c3 cs2 ds4 户头名称 ha0·c7 单位：元·底边全显式有框)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "单位：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(3, 2, 1, "=select( 'ds4', 'AAA031')", null, "0", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, "单位：元", null, "1", "1", null, "0", "0001"),
        ),
        4 to listOf(
            // Row4 H20: 表头一行(L1 右框 0010·L4 rs1·L2/L3/L5/L6/L7 rs2 主格 bold1)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "所属单位", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "已参保", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(5, 1, 2, "工伤0.2%", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(6, 1, 2, "滞纳金", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(7, 1, 2, "缴费合计", null, "1", "1", null, "1", "1111"),
        ),
        5 to listOf(
            // Row5 H23: 表头二行(L4 人数/L5 大病险/L6 滞纳金/L7 缴费合计 bold1·L2/L3=
            // Row4 rs2 覆盖伴随格照录 occupied 吸收)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "人数", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "大病险", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "滞纳金", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "缴费合计", null, "1", "1", null, "1", "1111"),
        ),
        6 to listOf(
            // Row6 H20: 扩展数据带(ds1 逐行·缺席=无框 548 两分规则·L5-L7 lmfalse 伴随格
            // 随行扩展·边框照录)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'ATB930')", null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, "=get( 'ds1', 'XH')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'ATB931')", null, "1", "1", null, "0", "1001"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'ATJ0F2')", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'BBA004')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'ATJ0F6')", null, "1", "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'ATJ0F5')", null, "1", "1", null, "0", "1000"),
        ),
        7 to listOf(
            // Row7 H20: 合计带(c2 cs2 合计 bold1·L4-L7 ext1 ds2 四列)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 2, 1, "合计", null, "1", "1", null, "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=select( 'ds2', 'ATJ0B2')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=select( 'ds2', 'BBA004')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=select( 'ds2', 'ATJ0B6')", null, "1", "1", null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "=select( 'ds2', 'ATJ0B5')", null, "1", "1", null, "0", "1111"),
        ),
        8 to listOf(
            // Row8 H100: 签注带(c2 cs4 领导审批四空隙 verbatim+c6 cs2 制表人 ds3·c7 ext1)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 4, 1,
                "领导审批：                  部长、分管领导审批：                  财务审核：                  业务审核：",
                null, null, "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1011"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(6, 2, 1, "='制表人：'+select( 'ds3', 'AAE019')",
                null, null, "1", null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1100"),
        ),
        9 to listOf(
            // Row9 缺省高: 空带(全带显式无框·L7 ha1/va1 缺席照录)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
        ),
    )

    /** 行高(定义 Height pt; R1/R2/R9 缺席=引擎缺省 15pt·492/547/548 同族) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(
        3 to "18", 4 to "20", 5 to "23", 6 to "20", 7 to "20", 8 to "100")
}
