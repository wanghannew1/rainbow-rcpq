package com.jlrc.rcpq.web

/**
 * 单492 键② M22 转译正本·788f40a5(yb_xzry·市医保减员表格)报表定义转译数据。
 * 来源 = 旧库 UNIEAP_REPORT_DEFINE PKID=788f40a5-a063-4085-9802-5dd1e8eba01b(定义 dump
 * work/ddcp492/report_define_788f40a5.rdx·逐格底稿 rdx_layout_extract.txt :1-145·
 * CMP 基准 = work/ddcp492/ora_788f40a5_202110_{r1,p2,p29,p29post}_r1.html 8091 重放实拍)。
 * 调用面锚(tdcaf_cont.js, 读不受限): :17 doPrint 活态·:351-375(validate 门「请校验必录项!」
 * 半角·para=&aaa030&aae002&aaa100&abp016=1&atc9w1=3 字面量·window.open 直开·无 PRC 前置)。
 *
 * 与 10fdedb7(291)的异构要素+运行时定谳五件(逐条申报, 回执 492 对照表):
 * 1. ⭐副标题/「单位：元」/「或养老金」三处=定义在册产物不渲染: Row1 c3(副标题字面量, 被
 *    c2 ColSpan10×RowSpan2 覆盖)/Row3 c10(单位：元, 被 c9 ColSpan3 覆盖)/Row6 c8(或养老金,
 *    col8 Visible=false 隐列)——8091 产物页 1 实拍三处缺位=引擎跨格覆盖+可见性收缩天然复现,
 *    CellDef 照录(裁③ col8 数据照选照绑渲染隐藏·裁④ 副标题 verbatim 保留)。
 * 2. ⭐Linage=10/CountPage=true 分页(202110 域 285 行 29 页实拍; GET 通道恒渲首页·翻页=同
 *    URL 表单 POST nPage+cachedId=引擎 chrome)不复刻——新端单页全量渲染=旧末页结构自然推广:
 *    运行时实证「扩展带(row7)后的无 RegionType 行(row8 空隔带)仅末页渲染」(p29post tr12 在
 *    册·页 1 缺)+RegionType=2 行(9/10/11 脚注族)每页渲——单页含全部行带, 信息面等价零特判
 *    (申报件「分页面不复刻 chrome 形」·bdeb 族同申)。
 * 3. ⭐seqNum() 小写形(Row7 c2 定义 Value='=seqNum()' verbatim·引擎现匹配大写 SeqNum())
 *    →ExprEval 492 起大小写不敏感匹配; 行序号=扩展带实例序 1..N 全局连续(旧末页 177-179
 *    实拍=跨页连续·单页 1..N 同构)。
 * 4. ⭐列宽: Row3 c2 承载行实拍 45,60,60,60,120,80,40,40,60=565pt 逐格合——col5/col11 定义
 *    Col 属性缺席=引擎缺省 60pt 实拍(非 291 批 45pt 近似面), 本正本显式写 "60" 照录(291
 *    申报 6 同法); col1/col8 Visible=false=! 恒隐。
 * 5. 边框语义(290 裁定① 恒行): 显式 '0'=无框·68719476736(2^36)=有框·缺席=默认有框。
 *    Row7 c11 无 ha/va 属性(产物 u_r010 独立类之因)照录 null/null。
 * 6. ⭐fmt 只施数值型(492 手烟 CMP 对拍翻案·申报件验收制②回源腿): 定义 Row7 c5/c6/c7/c9/
 *    c10 在册 fmt='0.00', 但旧引擎格式化=值型驱动(NUMBER→DecimalFormat 施用·efe atd043
 *    CMP 实证正向; VARCHAR2 字符串恒 verbatim·788 c6 AAC002 身份证号 18 位数值形
 *    ora_788f40a5_202110_r1 实拍='220204198908162725' 未受 0.00 格式化=负向双证)——
 *    TC9W1 全部可见取数列 varchar(aac002/aaa005/aac003/abp005/CASE 臂/STR 臂), 译 fmt=null
 *    (字符串经 fmtNum 数值形解析曾产出身份证号带 .00 差异面已修); c2 seqNum fmt='0' 保留
 *    (SeqNum 数值族·两侧逐位同 '1'); c1 BAZ001/c8 AAA302_1 恒隐不渲染, fmt 照定义 verbatim
 *    保留(转译存档面)。
 *
 * 数据集(ds SQL verbatim=rdx_datasets_extract.txt, PG 翻写在 ReportPilotController.renderYbXzry):
 * ds1=TC9W1 CASE 三臂(变更类型 STR1/STR2 √□)+SUBSTR(ABP005,3,4)+ORDER BY BAZ001;
 * ds4=aa03 填报日期(sysdate→now() 同形·裁⑤)。
 */
object ReportPilotYbXzryLayout {

    /** 11 列(col1/col8=! 恒隐·col5/col11=引擎缺省 60pt 实拍照录·申报 4) */
    val COLS: List<ReportPilotLayout.ColDef> = listOf(
        ReportPilotLayout.ColDef(1, "5", "!"),
        ReportPilotLayout.ColDef(2, "45", null),
        ReportPilotLayout.ColDef(3, "60", null),
        ReportPilotLayout.ColDef(4, "60", null),
        ReportPilotLayout.ColDef(5, "60", null),
        ReportPilotLayout.ColDef(6, "120", null),
        ReportPilotLayout.ColDef(7, "80", null),
        ReportPilotLayout.ColDef(8, "60", "!"),
        ReportPilotLayout.ColDef(9, "40", null),
        ReportPilotLayout.ColDef(10, "40", null),
        ReportPilotLayout.ColDef(11, "60", null),
    )

    /** 11 行带(l/cs/rs/值·表达式/fmt/ha/va/fs/bold/边框 TLRB('1'=on·显式0=无框·缺席=ON))
     *  ——被跨格覆盖的格(c3 副标题/单位：元 等)照录定义, 渲染器 occupied 收缩天然不渲染。 */
    val BANDS: Map<Int, List<ReportPilotLayout.CellDef>> = mapOf(
        1 to listOf(
            // Row1: 标题带(c2 cs=10 rs=2 跨 2-11 覆盖副标题 c3; fs22 bold 居中)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 10, 2, "基本医疗保险参保登记表", null, "1", "1", "22", "1", "0000"),
            // 副标题(quirk 字面量 verbatim·被 c2 覆盖不渲染·运行时定谳 1)
            ReportPilotLayout.CellDef(3, 1, 1, "市医保substr(aae002,1,4)年(substr(aae002,5,2)月医疗保险明细",
                null, "1", "1", "12", "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1111"),
        ),
        2 to listOf(
            // Row2: 标题 RowSpan 续行(col2 被占)·T/L/R 有框 B=0 显式
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1110"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1110"),
        ),
        3 to listOf(
            // Row3: 单位编号带(cs3 c2)·c9 cs=3 覆盖 9-11(「单位：元」c10 被覆盖不渲染)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 3, 1, "单位编号：105185", null, "0", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "0", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "1010"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", "10", "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 3, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, "单位：元", null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0110"),
        ),
        4 to listOf(
            // Row4: 单位名称(ds4 AAA031 表达式 cs4)+法人签字或盖章(cs3)+填报日期(ds4 TBRQ cs3)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 4, 1, "='单位名称：'+select( 'ds4', 'AAA031')",
                null, null, "1", "10", "0", "0001"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0011"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", "10", "0", "0001"),
            ReportPilotLayout.CellDef(6, 3, 1, "法人签字或盖章：", null, "1", "1", null, "0", "0001"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1101"),
            ReportPilotLayout.CellDef(9, 3, 1, "=select( 'ds4', 'TBRQ')", null, "1", "1", "10", "0", "0001"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0001"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0001"),
        ),
        5 to listOf(
            // Row5: 表头一(序号/个人编号/姓名/性别/身份证号/变更类型 rs2·变动情况 cs2 跨 9-10·
            // 备 注 rs2·缴费基数 c8 隐列)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 2, "序号", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(3, 1, 2, "个人编号", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(4, 1, 2, "姓名", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(5, 1, 2, "性别", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(6, 1, 2, "身份证号", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(7, 1, 2, "变更类型", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "缴费基数", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(9, 2, 1, "变动情况\t\r\n", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0111"),
            ReportPilotLayout.CellDef(11, 1, 2, "备 注", null, "1", "1", "11", "1", "1111"),
        ),
        6 to listOf(
            // Row6: 表头二(或养老金 c8 隐列不渲染·增/减 c9/c10·2-7/11 被 rs2 占)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "1011"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "或养老金\r\n", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "增\r\n", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, "减\r\n", null, "1", "1", "11", "1", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1111"),
        ),
        7 to listOf(
            // Row7: 扩展带(c1 BAZ001 隐左主元 fmt0·c2 seqNum() 小写 verbatim·c3-10 get ds1·
            // c11 空备注无 ha/va=u_r010 独立类之因·col8 隐列照绑)
            ReportPilotLayout.CellDef(1, 1, 1, "=select( 'ds1', 'BAZ001')", "0", null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(2, 1, 1, "=seqNum()", "0", "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(3, 1, 1, "=get( 'ds1', 'AAA005')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(4, 1, 1, "=get( 'ds1', 'AAC003')", "0", "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(5, 1, 1, "=get( 'ds1', 'ABP005')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(6, 1, 1, "=get( 'ds1', 'AAC002')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(7, 1, 1, "=get( 'ds1', 'ABP016')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(8, 1, 1, "=get( 'ds1', 'AAA302_1')", "0.00", "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(9, 1, 1, "=get( 'ds1', 'STR1')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(10, 1, 1, "=get( 'ds1', 'STR2')", null, "1", "1", "11", "0", "1111"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, "11", "0", "1111"),
        ),
        8 to listOf(
            // Row8: 空隔带(旧仅末页渲染·单页全量自然含; 全带 T=ON 余显式 0)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "1000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "1000"),
        ),
        9 to listOf(
            // Row9: 签注带(单位经办人…cs10 全显式无框·尾格被覆盖)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 10, 1,
                "单位经办人：（签字或加盖名章）              单位经办人联系电话：                登记审核处经办人：",
                null, null, "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0010"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0110"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0100"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0110"),
        ),
        10 to listOf(
            // Row10: 空带(全显式无框)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0000"),
        ),
        11 to listOf(
            // Row11: 变更类型图例带(cs10·被覆盖尾格 c11 照录)
            ReportPilotLayout.CellDef(1, 1, 1, null, null, null, null, null, "0", "0000"),
            ReportPilotLayout.CellDef(2, 10, 1, "变更类型：新参保； 续保； 停保； 在职转退休； 退保； 其他。",
                null, "0", "1", "11", "0", "0000"),
            ReportPilotLayout.CellDef(3, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(4, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(5, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(6, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(7, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(8, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(9, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(10, 1, 1, null, null, "1", "1", null, "0", "0000"),
            ReportPilotLayout.CellDef(11, 1, 1, null, null, null, null, null, "0", "0111"),
        ),
    )

    /** 行高(定义 Height pt; 缺席=引擎缺省 15pt·Row1/2/4/6/8/10 无 Height) */
    val ROW_HEIGHTS: Map<Int, String> = mapOf(3 to "18", 5 to "20", 7 to "20", 9 to "20", 11 to "20")
}
