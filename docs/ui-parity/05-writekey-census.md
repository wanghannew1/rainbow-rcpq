> 【327 批整理注记 2026-12-10】本文所引历史脚本（scripts/ 下 e2e_bc*/probe_ddcp*/probe_write*/w*_smoke·norm*/census*/norm281*/uat_* 族）与历史批盘档（work/ddcp257~ddcp321 系·含 _auto）已于 327 整理批挪入 `work/backup_tidy_20261210/`（原相对路径镜像保留·全程零删除·映射表 `work/ddcp327/327_move_plan.tsv`）；六绿脚本、scripts/db|replay、work/ddcp305|ddcp323 及种子迁移数据族留原位未动。按原路径经映射可溯。

# 写键普查清单终稿(249 单§三.1·三证合一·全面实弹底册)

扫描面: static/js/pages/*.js 全部 el-button 写类键＋GRIDS save 通道码(键集口径=初稿 census_247 73 键)
通道实码=函数体括号配平**全量**提取(interaction REQ/api.proc/api.wb)·registry 在册核=interactions.json 684 卡

| 页面文件 | 键名 | 函数 | 类型 | 状态 | 通道实码 | registry | 灰置分类 | tip 要点 |
|---|---|---|---|---|---|---|---|---|
| approval.js | 新增 | newG | 增 | 活 | — | — |  | 旧端新增键映射 Q(开夹具表单); 249 件1 修后主键留空保存=序列发号 insert(原空串提交 detached persist 必 |
| approval.js | 保存 | saveG | 改 | 活 | — | — |  | 'REQ update 通道 rows 整行 ('+ (p.g.save／／'') +')' |
| approval.js | 删除 | — | 删 | 灰置 | — | — | 二阶段 | 未接线: 审批.md 删除键无独立接口信号; 铁律=逻辑删除(作废标记), 二阶段按改造清单处理 |
| approval.js | 导出列表 | — | 导 | 灰置 | — | — | 二阶段 | 未接线: 无后端导出通道(报盘 POI 域另行评估) |
| approval.js | 个人编号导入更新 | — | — | 灰置 | — | — | 二阶段 | 未接线: 旧端 tdgf_dialog_import 无注册码, 导入通道属 /import 域二阶段 |
| approval.js | 保存 | saveAz | 改 | 条件灰置 | interaction:REQ-azaa_cont-ab01Store-Update | ✓ |  | REQ-azaa_cont-ab01Store-Update→azaaService.update→saveUnitTree(调 PRC_C |
| approval.js | 联系人 | loadContacts | 写? | 条件灰置 | interaction:REQ-azaa_dialog_contact-ab07Store-query | ✓ |  | 弹窗: ab07Store 查询+doSave(saveContact) |
| approval.js | 附件管理 | — | — | 灰置 | — | — | 二阶段 | 未接线: 附件上传域无后端通道 |
| approval.js | 保存 | saveContact | 改 | 活 | interaction:REQ-azaa_dialog_contact-ab07Store-save | ✓ |  |  |
| approval.js | 保存 | saveAzab | 改 | 条件灰置 | interaction:REQ-azab_cont-ab01Store-save | ✓ |  | REQ-azab_cont-ab01Store-save→azabService.update→PRC_单位基本信息变更(auditUnit |
| approval.js | 信封打印 | — | — | 灰置 | — | — | 二阶段 | 未接线: 打印域无后端 |
| approval.js | 附件管理 | — | — | 灰置 | — | — | 二阶段 | 未接线: 附件域无后端 |
| approval.js | 暂存 | tdaaSave | 改 | 活 | interaction:REQ-tdaa_cont-Commit; interaction:REQ-tdaa_cont-Save | ✓ |  | REQ-tdaa_cont-Save→tdaaService.doSave{tb90,tb91} |
| approval.js | 提交到审核 | tdaaSave | 写? | 活 | interaction:REQ-tdaa_cont-Commit; interaction:REQ-tdaa_cont-Save | ✓ |  | REQ-tdaa_cont-Commit→tdaaService.doCommit (旧 TB93 提交门未迁·新侧服务端自动建 TB93  |
| approval.js | 清屏 | newTdaa | 写? | 活 | — | — |  | 弹窗 tb93 查询/保存 + 同步结算单元名称=PROC PRC_变更结算单元名称(069 移植真门) |
| approval.js | 保存 | saveTb93 | 改 | 活 | interaction:REQ-tdaa_dialog_tb93-tb93Store-save | ✓ |  |  |
| approval.js | 同步结算单元名称 | syncTb93 | 写? | 活 | proc:PKG_SYNCHR_UPDATE.PRC_变更结算单元名称 | ✓ |  | PROC PKG_SYNCHR_UPDATE.PRC_变更结算单元名称 (tb93/tc93/tc90 三表同改, 069 波 golden |
| approval.js | 续签申请 | openXq | 写? | 活 | interaction:REQ-tdab_dialog_xq-tb90Store-Q | ✓ |  | 弹窗 xq: tb90Store_xq 查询 + doContinue{new,tmp,tb91} |
| approval.js | 终/中止 | openZz | 写? | 活 | — | — |  | 弹窗 zz: tb90Store-Save update(atb90r='4') |
| approval.js | 提交到审核 | tdbContinue | 写? | 活 | interaction:REQ-tdab_dialog_xq-tb90Store-Update | ✓ |  | REQ-tdab_dialog_xq-tb90Store-Update→tdabService.doContinue |
| approval.js | 提交到审核 | tdbTerminate | 写? | 活 | interaction:REQ-tdab_dialog_zz-tb90Store-Save | ✓ |  | REQ-tdab_dialog_xq-tb90Store-Update→tdabService.doContinue |
| approval.js | 提交到审核 | tdacCommit | 写? | 活 | interaction:REQ-tdac_cont-tb92Store-Save | ✓ |  | REQ-tdac_cont-tb92Store-Save (TB92 变更落库通道); AB01 组别 HQL 门在过程内 |
| approval.js | 高级查询 | tdacQueryDlg | 写? | 活 | interaction:REQ-tdac_dialog_query-tb90Store-Q | ✓ |  | GET REQ-tdac_cont-tb90Store-Q; 高级查询弹窗 REQ-tdac_dialog_query |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-tdga_cont-aa92Store-Save | ✓ |  |  |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-tdga_cont-aa93Store-Save | ✓ |  |  |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-tdgb_cont-aa94Store-Save | ✓ |  |  |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-tdgc_cont-aa95Store-Save | ✓ |  |  |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-tdgg_cont-update | ✓ |  |  |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-a711678dd2f04e0ead33b960a4c9a070 | ✓ |  |  |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-0b844c5b381e4377baee5ef9aed16d97 | ✓ |  |  |
| approval.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-bbfe0e465bbb4b0c8b5f31b90529b2ce | ✓ |  |  |
| audit.js | 批量审核通过 | batchPass | 写? | 活 | — | — |  | 旧 doPass tdbd_cont.js:211-283 分桶忠实: '23'/'27'→PRC_员工终止审核_批量(终止业务落账 TC9 |
| audit.js | 批量审核不通过 | batchNoPass | 写? | 活 | proc:PKG_人才派遣.PRC_员工批量审核不通过 | ✓ |  | 旧 doPass tdbd_cont.js:211-283 分桶忠实: '23'/'27'→PRC_员工终止审核_批量(终止业务落账 TC9 |
| audit.js | 错误数据删除 | delError | 写? | 活 | proc:PKG_人才派遣.PRC_删除员工 | ✓ |  | 旧 doDel tdbd_cont.js:375-409: PRC_删除员工(atc900, 六表清理 TC90_LIST/TC90/TC9 |
| audit.js | 报盘导出(江南) | expbz | 写? | 活 | — | — |  | 旧 doDel tdbd_cont.js:375-409: PRC_删除员工(atc900, 六表清理 TC90_LIST/TC90/TC9 |
| audit.js | 报盘导出(江南-1) | expbz | 写? | 活 | — | — |  | 旧 doExpbz2 tdbd_cont.js:65-76: 同上 15 列, 条件 aaa030='2'(江南-1 户头); 旧 UI 未 |
| audit.js | 批量通过 | batchPass2 | 写? | 活 | — | — |  | 审批.md 原文: 批量通过→proc PKG_RCPQ.PRC_COMFIRM_SH(真门) |
| audit.js | 处理 | — | — | 条件灰置 | — | — |  |  |
| audit.js | {{ st.dlg.d.save.label }} | (动态句柄) | 写? | 活 | — | — |  |  |
| audit.js | 关闭 | (动态句柄) | 写? | 活 | — | — |  |  |
| audit.js | 全 部 审 核 通 过 | passJs | 写? | 活 | proc:PKG_RCPQ_FZ.PRC_PASS_JS | ✓ |  | 旧 mxjs.js doPass :40-58→PKG_RCPQ_FZ.PRC_PASS_JS(atc900,'3'); 铁律1: 生产包体 |
| audit.js | 审 核 不 通 过 | passJs | 写? | 活 | proc:PKG_RCPQ_FZ.PRC_PASS_JS | ✓ |  | 旧 mxjs.js doPassNo :16-34→PRC_PASS_JS(atc900,'4'); 文案 :27-30 verbatim |
| audit.js | 关 闭 | (动态句柄) | 写? | 活 | — | — |  | 旧 mxjs.js doPassNo :16-34→PRC_PASS_JS(atc900,'4'); 文案 :27-30 verbatim |
| calc.js | 计算 | run | 写? | 活 | proc:PKG_人才派遣公共.PRC_计算险金 | ✓ |  |  |
| change.js | 校验+提交 | renewRun | 写? | 活 | proc:PKG_派遣批量导入.PRC_员工续签提交; proc:PKG_派遣批量导入.PRC_员工续签校验; wb:/batch/; wb:/renew-batch | ✓ |  | 匹配生效合同→写签订历史 TC90_QDLS+atc90f='2' |
| change.js | 校验+提交 | termRun | 写? | 活 | proc:PKG_派遣批量导入.PRC_员工终止导入提交; proc:PKG_派遣批量导入.PRC_员工终止导入校验; wb:/batch/; wb:/terminate-batch | ✓ |  | PRC_员工终止导入提交: 报减名册/工资结束年月 atc90av/费用结束年月 aae003; 有效合同走审核 TB911=23 |
| hire.js | ③ 生成批次 → 校验 → 提交 | run | 写? | 活 | proc:PKG_派遣批量导入.PRC_员工导入提交; proc:PKG_派遣批量导入.PRC_员工导入校验; wb:/batch/; wb:/hire-batch | ✓ |  | PRC_员工导入校验/PRC_员工导入提交; 新系统合并为一键(新签批次 TC90_BP→TB91 待审) |
| hz.js | 生成名册并推送 | push | 写? | 条件灰置 | wb:/hz/push | ✓ |  | 旧报增名册导入为生产即 INVALID 死包未移植; 新系统由合同推导推送 TC9W(等效替代) |
| hz.js | 审核通过(勾选) | pass | 写? | 活 | wb:/hz/pass | ✓ |  | tc90.atc90p='0'; TC9W 更新沿用旧系统报错行为 |
| hz.js | 延续至下月(勾选) | nextMonth | 写? | 活 | wb:/hz/next | ✓ |  | tc90.aaa201 社保参保年月+1; TC9W 更新沿用旧系统报错行为 |
| hz.js | {{ isHf() ? "登记回盘结果" : "报增成功" }} | openOk | 写? | 活 | — | — |  | isHf() ? '写 TC9W_BP02 正常行(基数/比例缺省=名册值), 异动回盘校验→提交后更新 TC90.ATC90W/AAA00 |
| hz.js | 报增失败 | confirmNo | 其他写 | 活 | wb:/hz/confirm | ✓ |  | 登记异议(aaa90w='2'+原因), 回盘提交后转参保异议 |
| hz.js | {{ isHf() ? "异动校验" : "成功校验" }} | check | 写? | 活 | — | — |  | isHf() ? '已移植过程 PRC_公积金异动回盘校验(清洗+匹配+编号/比例校验; W0#1: 旧校验尾置终态被注释→移至提交后)'  |
| hz.js | 回盘提交 | commit | 写? | 活 | — | — |  | isHf() ? '已移植过程 PRC_公积金异动回盘提交(参保成功回写 TC90.ATC90W/AAA004/比例/基数+停保+TC90_ |
| hz.js | 封存校验 | fcCheck | 写? | 活 | — | — |  | 封存校验净效果=文本清洗(旧系统逐行结果回写被注释, 忠实); 封存提交回写 TC90.AAA004(ATC90W='2'时同时清) + 桶 |
| hz.js | 封存提交 | fcCommit | 写? | 活 | — | — |  | 封存校验净效果=文本清洗(旧系统逐行结果回写被注释, 忠实); 封存提交回写 TC90.AAA004(ATC90W='2'时同时清) + 桶 |
| hz.js | 异议校验 | yyCheck | 写? | 活 | — | — |  | 异议校验: ABP003 含'100066835'+'状态封存'→启封, 否则异议; 提交: 启封置 TC9U.ATC9U1='2'/ATC |
| hz.js | 异议提交 | yyCommit | 写? | 活 | — | — |  | 异议校验: ABP003 含'100066835'+'状态封存'→启封, 否则异议; 提交: 启封置 TC9U.ATC9U1='2'/ATC |
| hz.js | 补差校验 | bjCheck | 写? | 活 | proc:PKG_保险人员增减.PRC_省医保基数补差回盘校验 | ✓ |  | 已移植过程 PRC_省医保基数补差回盘校验/提交(按 AAA005 医保个人编号匹配+当月 TC93 校验; 提交重建 TJ0B2 台账,  |
| hz.js | 补差提交 | bjCommit | 写? | 活 | proc:PKG_保险人员增减.PRC_省医保基数补差回盘提交 | ✓ |  | 已移植过程 PRC_省医保基数补差回盘校验/提交(按 AAA005 医保个人编号匹配+当月 TC93 校验; 提交重建 TJ0B2 台账,  |
| hz.js | 补差确认 | buchaQueRen | 其他写 | 活 | proc:PKG_保险人员增减.PRC_保险补差确认 | ✓ |  | 已移植过程 PRC_省医保基数补差回盘校验/提交(按 AAA005 医保个人编号匹配+当月 TC93 校验; 提交重建 TJ0B2 台账,  |
| hz.js | 取消确认 | buchaQueRen | 写? | 活 | proc:PKG_保险人员增减.PRC_保险补差确认 | ✓ |  | 已移植过程 PRC_省医保基数补差回盘校验/提交(按 AAA005 医保个人编号匹配+当月 TC93 校验; 提交重建 TJ0B2 台账,  |
| hz.js | 工资表生成 | gzb | 写? | 活 | proc:PKG_保险人员增减.PRC_省医保工资表 | ✓ |  | 已移植过程 PRC_省医保工资表(重建 TC9W_BP07, 险金引擎计算五险扣款; 当月已回盘则拒绝) |
| hz.js | 减免校验 | gsJmCheck | 写? | 活 | proc:PKG_保险人员增减.PRC_省工伤减免校验 | ✓ |  | 已移植过程 PRC_省工伤减免校验/提交(按 AAA009 编号匹配+TC09 重建; 额度/合计零值拒) |
| hz.js | 减免提交 | gsJmCommit | 写? | 活 | proc:PKG_保险人员增减.PRC_省工伤减免提交 | ✓ |  | 已移植过程 PRC_省工伤减免校验/提交(按 AAA009 编号匹配+TC09 重建; 额度/合计零值拒) |
| hz.js | 补差校验 | gsBcCheck | 写? | 活 | proc:PKG_保险人员增减.PRC_省工伤基数补差回盘校验 | ✓ |  | 已移植过程 PRC_省工伤基数补差回盘校验/提交(跨年所属期逐月摊分 TJ0B3; 缺月校验仍置'3'忠实; 旧 DELETE TJ0B3  |
| hz.js | 补差提交 | gsBcCommit | 写? | 活 | proc:PKG_保险人员增减.PRC_省工伤基数补差回盘提交 | ✓ |  | 已移植过程 PRC_省工伤基数补差回盘校验/提交(跨年所属期逐月摊分 TJ0B3; 缺月校验仍置'3'忠实; 旧 DELETE TJ0B3  |
| hz.js | 补差确认 | buchaQueRen | 其他写 | 活 | proc:PKG_保险人员增减.PRC_保险补差确认 | ✓ |  | 已移植过程 PRC_省工伤基数补差回盘校验/提交(跨年所属期逐月摊分 TJ0B3; 缺月校验仍置'3'忠实; 旧 DELETE TJ0B3  |
| hz.js | 取消确认 | buchaQueRen | 写? | 活 | proc:PKG_保险人员增减.PRC_保险补差确认 | ✓ |  | 已移植过程 PRC_省工伤基数补差回盘校验/提交(跨年所属期逐月摊分 TJ0B3; 缺月校验仍置'3'忠实; 旧 DELETE TJ0B3  |
| hz.js | 取消 | (动态句柄) | 取消 | 活 | — | — |  |  |
| hz.js | 登记 | saveOk | 写? | 活 | wb:/hz/confirm | ✓ |  |  |
| imports.js | 下载模板 | downloadTemplate | 写? | 活 | — | — |  | '东软: 弹窗[模板下载]键下发静态 .xls; 新系统由 sys_import_mapping 配置反向生成 xlsx, 列头=映射中文名 |
| imports.js | 校验 | check | 写? | 条件灰置 | — | — |  | t.check + ' — 逐行身份证解析/代码项比对/有效合同冲突等, 结果写回批次行 ace10a(3 过/2 拒+ace10b 原因) |
| imports.js | 提交 | commit | 提交 | 条件灰置 | — | — |  | t.commit + ' — ' + t.note |
| insure.js | 社保退休停保 | sbStop | 写? | 活 | — | — |  | TC90.ATC90P='1'+AAA204/AAA209=停保年月; 停保年月 yyyymm 格式校验 |
| insure.js | 医保退休停保 | ybStop | 写? | 活 | — | — |  | 市属 ATC90PA='1'/省 '0'+AAA602/604/609=AAC008 追加'80'(退休标识) |
| insure.js | 生成补收基数 | bushou | 写? | 活 | proc:PKG_人才派遣公共.PRC_保险补收基数_个人 | ✓ |  | 三段(社保/医保仅省/公积金)按年分段写 TC08; 本年段不写=源语义; 重跑幂等(UK_TC08) |
| insure.js | 变更参保地 | biangeng | 写? | 活 | — | — |  | 守卫链(属地未变/未选参保/未参保成功/当月已结算)+旧合同置'5'跨险种'4'+新合同发号; 属地字典暂缓=忠实逗号串语义 |
| jishu.js | 核对 | hd | 写? | 活 | proc:PKG_缴费基数.PRC_ | ✓ |  | 资格判定(SYSDATE 年度窗口)+申报基数核对, AAE214 置 3/0 |
| jishu.js | 确认 | qr | 其他写 | 活 | proc:PKG_缴费基数.PRC_ | ✓ |  | 基数落 TC90 + AA97 置'1'+经办件套; 仅对 AAE214='3' 行生效 |
| jishu.js | 校验 | impCheck | 写? | 活 | proc:PKG_缴费基数.PRC_基数导入校验 | ✓ |  | Excel 导入面(lemis.imp)属旧系统; 本页消费其产物 AA97_BP(ACE100 批次) |
| jishu.js | 提交 | impCommit | 提交 | 活 | proc:PKG_缴费基数.PRC_基数导入提交 | ✓ |  | AA97 落库(属地择一)+AA97_BP 置'1'; UK 命中走 UPDATE(已确认线 AAE214=1 不覆写) |
| jishu.js | 生成模板 | sxTemplate | 写? | 活 | proc:PKG_缴费基数.PRC_公积金基数上下限模板 | ✓ |  | AA98 省市现窗×TC90 候选出窗员工→TC0A_BP01(导出弹窗属旧系统 Excel 面) |
| jishu.js | 校验 | sxCheck | 写? | 活 | proc:PKG_缴费基数.PRC_公积金基数上下限调整校验 | ✓ |  | 校验: 比例{12,7}整数段+补缴三查+只查省限出窗; 提交: TC0A 落库+UK 命中 UPDATE(已审不覆写) |
| jishu.js | 提交 | sxCommit | 提交 | 活 | proc:PKG_缴费基数.PRC_公积金基数上下限调整提交 | ✓ |  | 校验: 比例{12,7}整数段+补缴三查+只查省限出窗; 提交: TC0A 落库+UK 命中 UPDATE(已审不覆写) |
| jishu.js | 通过 | audit | 审 | 活 | proc:PKG_缴费基数.PRC_公积金基数上下限调整审核 | ✓ |  | 通过: TC90.AAA303←AAA303_1+AA97 同步+AA97_BG 台账; 驳/取消已审态回滚; 转款已确认(TJ0D1/TJ |
| jishu.js | 驳回 | audit | 审 | 活 | proc:PKG_缴费基数.PRC_公积金基数上下限调整审核 | ✓ |  | 通过: TC90.AAA303←AAA303_1+AA97 同步+AA97_BG 台账; 驳/取消已审态回滚; 转款已确认(TJ0D1/TJ |
| jishu.js | 取消审核 | audit | 取消 | 活 | proc:PKG_缴费基数.PRC_公积金基数上下限调整审核 | ✓ |  | 通过: TC90.AAA303←AAA303_1+AA97 同步+AA97_BG 台账; 驳/取消已审态回滚; 转款已确认(TJ0D1/TJ |
| jishu.js | 生成清单 | wsbGen | 写? | 活 | proc:PKG_缴费基数.PRC_ | ✓ |  | 按单元生成 AA97_DW 清单+AA97_GR 名册(资格判定+已申报排除); 名册弹窗属旧系统 Excel 面 |
| jishu.js | 查询清单 | wsbLoad | 写? | 活 | — | — |  | 按单元生成 AA97_DW 清单+AA97_GR 名册(资格判定+已申报排除); 名册弹窗属旧系统 Excel 面 |
| money.js | 导入 TB97 | arriveRun | 写? | 活 | proc:PKG_派遣批量导入.PRC_工行到账导入提交; proc:PKG_派遣批量导入.PRC_工行到账导入校验; wb:/arrival-batch; wb:/batch/ | ✓ |  | 银行回单 Excel→TB97_BP→TB97, 新系统工作台化 |
| money.js | 下载模板 | downloadBankTemplate | 写? | 活 | — | — |  | '东软: 银行弹窗[模板下载]; 新系统由 sys_import_mapping 反向生成(' + curBank().sheet + ') |
| money.js | 上传导入 | uploadBank | 写? | 条件灰置 | wb:/batch/ | ✓ |  | '东软: 银行弹窗[模板下载]; 新系统由 sys_import_mapping 反向生成(' + curBank().sheet + ') |
| money.js | 校验 | checkBank | 写? | 条件灰置 | proc:PKG_派遣批量导入.; wb:/batch/ | ✓ |  | curBank().check + ' — 日期/金额格式逐行检查, 结果写回批次行' |
| money.js | 提交 | commitBank | 提交 | 条件灰置 | proc:PKG_派遣批量导入.; wb:/batch/ | ✓ |  | curBank().commit + ' — 批次行落 TB97(atc900=-1 待核销哨兵), 之后在下方到账认领选员工确认' |
| money.js | 导入 TB99 | invoiceRun | 写? | 活 | proc:PKG_派遣批量导入.PRC_发票导入提交; proc:PKG_派遣批量导入.PRC_发票导入校验; wb:/batch/; wb:/invoice-batch | ✓ |  | 发票 Excel→TB99_BP→TB99, 8 类费项目金额合计生成 atb993 项目编码串 |
| money.js | 确认认领 | claimConfirm | 写? | 活 | wb:/claim-confirm | ✓ |  | 旧 doCon: 守卫(已核销不可确认)→八列回填+ATB976 1→2; 已核销报『存在已经核销的，进行确认操作!』 |
| money.js | 取消确认 | claimUnconfirm | 写? | 活 | wb:/claim-unconfirm | ✓ |  | 旧 doDel: atc900 回 -1+八列清空+ATB976 2→1; 弹窗文案『删除』系旧怪癖忠实; 已核销报『无法批量取消!』 |
| money.js | 删除选中 | arrivalDelete | 写? | 条件灰置 | wb:/arrival-delete | ✓ |  | 旧 doDel: 守卫 atb972>0 已核销不可删(无 dstatus 限定)→DSTATUS='-1' 逻辑删; 报『有的已核销欠费， |
| money.js | 删除 | invoiceDelete | 删 | 活 | wb:/invoices/delete | ✓ |  |  |
| query.js | 查询 | azbaSearch | 写? | 活 | interaction:REQ-azba_cont-ac01Store-Query | ✓ |  |  |
| query.js | 保存变更 | azbaSave | 改 | 活 | interaction:REQ-azba_cont-ac01Store-Save | ✓ |  | REQ-azba_cont-ac01Store-Save→AzbaService.changeJbxx(整行 update 通道) |
| query.js | (GRIDS save 通道) | saveG | 改 | 活 | interaction:REQ-09cae331c8154ee49d34302fde2f5528 | ✓ |  |  |
| report.js | 生成名单 | gen | 提交 | 活 | — | — |  | 'PROC '+ZR+K.gen+'(aaa030+aae002+flag='+K.flag+'+aae011+'+K.param+'=参保 |
| report.js | 报增员工 | emp | 写? | 条件灰置 | — | — |  | 'PROC '+ZR+K.emp+'(id=atc900+aae002+aaa030+aaa020=参保属地12位+aae011; 旧页面传 |
| report.js | 确认可报盘 | — | — | 灰置 | — | — | 缺陷候选(后端缺口在途) | 需后端: PKG_人才派遣.PRC_COM_TC9W 在册但配套增减确认 proc 缺(9 件清单随回执)——整键待核发后接线 |
| report.js | 过月撤销/批量修改/导入 | — | — | 灰置 | — | — | 缺陷候选(后端缺口在途) | 需后端: 增减确认/过月/过月撤销 3 proc 本险种缺(清单随回执); 批量修改/导入=旧端映射 Q 无独立后端 |
| report.js | 查询 | yyLoad | 写? | 活 | interaction:REQ-tdcan_cont-tc9wStore-Q | ✓ |  | GET REQ-tdcan_cont-tc9wStore-Q (tc9wStore_grid) 只读 |
| salary.js | 一键: 编制 → 核对 → 提交 | run | 写? | 活 | proc:PKG_IMP.PRC_CHECK_TC93; proc:PKG_IMP.PRC_COMMIT_TC93; wb:/batch/; wb:/salary-setup | ✓ |  | 一键编制 TC93 当月行→核对→提交; 含三金额比对/最低工资 80% 门槛 |
| salary.js | 结算确认 | settleRun | 其他写 | 活 | — | — |  | PKG_费用结算.PRC_费用结算 — 旧弹窗 doConfirm 活跃键(tddd_dialog_compute.js:419): TB9 |
| salary.js | 取消结算 | settleRun | 写? | 活 | — | — |  | PKG_费用结算.PRC_撤销结算 — 旧弹窗 doDel(tddd_dialog_compute.js:232): 已确认门+个人清欠门, |
| salary.js | 下载模板 | tddgTemplate | 写? | 活 | — | — |  | Excel→/import/sys tc95_bp 批次(seq_tc95_id); 表头行 aac003='姓名' 判别面 |
| salary.js | 导入 Excel | tddgUpload | 写? | 活 | — | — |  | Excel→/import/sys tc95_bp 批次(seq_tc95_id); 表头行 aac003='姓名' 判别面 |
| salary.js | 提交(工资导入提交) | tddgCommit | 写? | 活 | — | — |  | PKG_工资发放.PRC_工资导入提交(ace100+atb930+aae002+atc937); 重复导入 DUP 门面在过程内 |
| salary.js | 审核通过 | tddgPass | 审 | 活 | — | — |  | PKG_工资发放.PRC_TC93_PASS(atc930 逗号串); 旧端两键=校验/不校验最低工资限制, 新侧单过程同门 |
| salary.js | 细项调整 | — | — | 灰置 | — | — | 二阶段 | 未接线: AA90 细项模板域无前端面(二阶段) |
| salary.js | 刷新工资行 | tddgLoad | 写? | 活 | interaction:REQ-tddd_dialog_compute-tc93Store-Q | ✓ |  | 未接线: AA90 细项模板域无前端面(二阶段) |
| salary.js | 查询 | tddbLoad | 写? | 活 | interaction:REQ-tddb_cont-tb90Store-Q | ✓ |  | GET REQ-tddb_cont-tb90Store-Q (tb90) |
| salary.js | 工资名册 | tddbDlg | 写? | 条件灰置 | interaction:REQ-tddb_dialog_export-tc90Store-Q | ✓ |  |  |
| salary.js | 导出工资名册 | tddbExport | 写? | 活 | — | — |  | PKG_工资发放.PRC_修改工资细项模板(atb930+atc931+atc932+atc937) — 名字叫模板实为名册导出面(审批清单 |
| salary.js | 关闭 | (动态句柄) | 写? | 活 | — | — |  | PKG_工资发放.PRC_修改工资细项模板(atb930+atc931+atc932+atc937) — 名字叫模板实为名册导出面(审批清单 |
| salary.js | 按应发工资 | tdixRun | 写? | 活 | — | — |  | PKG_工资发放.PRC_按单位计算平均工资(lb=1) → tc93_pjgz; bc62 后端 e2e 12700/4=3175 已绿 |
| salary.js | 按实发工资 | tdixRun | 写? | 活 | — | — |  | PKG_工资发放.PRC_按单位计算平均工资(lb=2) → tc93_pjgz |
| salary.js | 刷新结果 | tdixLoad | 写? | 活 | interaction:REQ-ea143cb5a32f48288ab1b6effc573f9c | ✓ |  | PKG_工资发放.PRC_按单位计算平均工资(lb=2) → tc93_pjgz |
| salary.js | 重新计算补偿金 | tddxCalc | 写? | 活 | — | — |  | PKG_工资发放.PRC_计算补偿金(atc900+atb930+atd049); TB93 atb90y 门在过程内 |
| salary.js | 查询 | tddxLoad | 写? | 活 | interaction:REQ-tddg_cont-Q | ✓ |  | td04Store_no(通用 Q 码+显式 store 兜底, 零新增后端) |
| salary.js | 批量导入 | — | — | 灰置 | — | — | 有意不接(等效替代) | 已在 special.js 补偿金路(td04_bp)接线, 此处不重复 |
| salary.js | 确认/删除/打印 | — | — | 灰置 | — | — | 二阶段 | 未接线: 确认=审核标记域/删除=逻辑删除铁律/打印=无后端(二阶段) |
| salary.js | 保存 | tddxSave | 改 | 条件灰置 | interaction:REQ-f779089b55d84503869fe4a06ba7e77b | ✓ |  | REQ-f779089b→LemisBusinessMgrPoJo.update (update 通道 rows 整行) |
| social.js | 报盘导出 | exportXls | 导 | 活 | — | — |  | 东软导出名册后人工对局方模板贴数; 新系统直接生成局方可报盘文件(参保登记/停保 .xlsx, 医保拆省/市 zip), 属增强 |
| special.js | 下载模板 | downloadTemplate | 写? | 活 | — | — |  | '东软: 专项弹窗[模板下载]键; 新系统由 sys_import_mapping 反向生成 xlsx, 列头在第 ' + t.head + |
| special.js | 校验 | check | 写? | 条件灰置 | — | — |  | t.check + (t.needYm ? '(需异动年月 aae002)' : '') + ' — 逐行匹配/查重, 结果写回批次行 ac |
| special.js | 提交 | commit | 提交 | 条件灰置 | — | — |  | t.commit + ' — ' + t.note |
| tax.js | 下载模板 | downloadTemplate | 写? | 活 | — | — |  | 东软: 回盘弹窗[模板下载]; 新系统由 sys_import_mapping 反向生成 xlsx |
| tax.js | 校验 | check | 写? | 条件灰置 | — | — |  | t.pkg + t.check + ' — 行级原因写 ACE10B, 聚合消息逐字展示; 失败消息不上浮(appCode=1 口径)' |
| tax.js | 提交 | commit | 提交 | 条件灰置 | — | — |  | t.pkg + t.commit + ' — ' + t.note |
| tax.js | 生成报盘 | genBaopan | 提交 | 条件灰置 | — | — |  | 'PKG_税务接口.' + t.proc + '(aaa030/aae002/aae011) — ' + t.note |
| tax.js | 导出 CSV | csv | 写? | 活 | — | — |  | 'PKG_税务接口.' + t.proc + '(aaa030/aae002/aae011) — ' + t.note |
| tax.js | 比对 | compare | 写? | 条件灰置 | — | — |  | PKG_税务税收导入.PRC_数据比对(year+aae011) — TC93_SS 按人分组重算 TC93_DB(BDCE=差, 零差置  |
| tax.js | 全部确认 | allConfirm | 写? | 活 | — | — |  | tc93_dbStore AllConfirm — 按年度批量 aae214='1'+经办章(DC 框架审计五件套) |
| tax.js | 导出 CSV | csv | 写? | 活 | — | — |  | tc93_dbStore AllConfirm — 按年度批量 aae214='1'+经办章(DC 框架审计五件套) |
| tax.js | 确认 | confirmRow | 其他写 | 活 | — | — |  |  |
| tax.js | 不予补退 | nobtRow | 其他写 | 活 | — | — |  |  |
| tax.js | 导出 CSV | csv | 写? | 活 | — | — |  | TC93_DB 只读查询(东软: 全部导出/查询/清空); 新系统同源只读面 |
| yue.js | 重建月台账 | rebuild | 写? | 活 | proc:PKG_派遣保险月情况. | ✓ |  | 调对应 PRC_*月情况: 守卫(减员未审核/已确认跳过)→清表→按单元×在保员工经险金引擎重建 TJ 台账 |
| yue.js | 月转款确认 | confirm | 写? | 活 | proc:PKG_派遣保险月情况.PRC_月转款确认 | ✓ |  | PRC_月转款确认: TABNAME 白名单(TJ0A~F)→主表 AAEZZZ='1'+经办, 明细 AAE013='1'; 已确认月重建 |
| yue.js | 生成垫付台账 | dfCreate | 写? | 活 | proc:PKG_派遣保险月情况.PRC_月垫付情况 | ✓ |  | PRC_月垫付情况: 编排器硬序 社保11→医保21/22→工伤31/32→公积金41/42(清欠金额依次扣除, 次序不可调); V_TB9 |
| yue.js | 查询垫付台账 | dfLoad | 写? | 活 | — | — |  | PRC_月垫付情况: 编排器硬序 社保11→医保21/22→工伤31/32→公积金41/42(清欠金额依次扣除, 次序不可调); V_TB9 |
| yy.js | 反馈 | deal | 其他写 | 活 | — | — |  | flag=1 反馈(BACKSIGN 0→1, 市医保联动 TC9W1.ABP017); flag=2 取消(已转入拒) |
| yy.js | 取消反馈 | deal | 取消 | 活 | — | — |  | flag=1 反馈(BACKSIGN 0→1, 市医保联动 TC9W1.ABP017); flag=2 取消(已转入拒) |
| yy.js | 转入 | deal | 其他写 | 活 | — | — |  | 转入: BACKSIGN=1 前置, 状态列置 NULL(SAFESIGN 线)或 TC9W1.ABP016='0'; 取消转入: 状态列置 |
| yy.js | 取消转入 | deal | 取消 | 活 | — | — |  | 转入: BACKSIGN=1 前置, 状态列置 NULL(SAFESIGN 线)或 TC9W1.ABP016='0'; 取消转入: 状态列置 |
| yy.js | 执行同步 | ybSync | 写? | 活 | — | — |  | TC9W1 扫描(ATC9W1<>3): ABP016=0→异议行 INSIGN=1+TC90.ATC90PA=NULL; =2→重录异议+ |

合计键行 153（活 122·条件灰置 20·静态灰置 11）
状态口径: 活=可点; 条件灰置=:disabled="表达式"选中/批次门=活键(实弹须验证门行为); 静态灰置=裸 disabled 真未接线
静态灰置三分类: 二阶段 8·缺陷候选(后端缺口在途) 2·有意不接(等效替代) 1·死键 0
活键通道「—」计 52 键(纯前端/句柄式·排波时逐键入册核)

## 64 档位↔页面文件映射(b1_worklist.json 权威源·item.code 字串页面源码在网=承载)

| 档位 | code | 标题 | 承载页面 |
|---|---|---|---|
| I007 | tdbd | 员工信息审核 | audit |
| I092 | tdcay | 市医保异动报盘回盘 | hz, social |
| I011 | tdbp | 合同导入&信息更新 | hire, imports |
| I148 | tdlb | 发票导入 | money |
| I028 | tddd | 派遣单位月费用结算 | salary |
| I030 | tddx | 经济补偿金录入/确认 | salary, special |
| I139 | tdly | 到账（单位） | money |
| I115 | tdcbf | 生育津贴回盘 | special |
| I027 | tddg | 导入工资信息审核 | salary |
| I142 | tdlx | 发票申请（个人） | query |
| I122 | tdcaw | 特殊情况说明 | special |
| I085 | tdae | 审核信息处理 | audit |
| I044 | tdhdd | 发票信息查询 | query |
| I034 | tddaf | 个人补退导入 | special |
| I132 | tdce | 保险月垫付情况 | report, yue |
| I120 | tdcbi | 意外险导入 | special |
| I107 | tdcbj | 市医保应缴花名册 | yue |
| I009 | tdbl | 员工变更结算单元调转 | query |
| I002 | tdnb | 月结算情况 | query |
| I001 | tdna | 提醒事项管理 | query |
| I147 | tdla | 工资发放 | query |
| I144 | tdlv | 发票管理 | query |
| I118 | tdcbg | 医保参保地变更 | insure, report |
| I093 | tdcba | 市医保月转款情况 | yue |
| I088 | tdck | 社保异动报盘回盘 | hz |
| I084 | tdad | 协议信息审核 | audit |
| I081 | tdaa | 新签单位协议申请 | approval |
| I066 | azab | 单位基本信息变更 | approval |
| I065 | azaa | 单位基本信息维护 | approval |
| I064 | tdix | 平均工资（按结算单元） | query, salary |
| I050 | tdhb | 公积金基数上下限调整查询 | query |
| I043 | tdhcc | 费用垫付查询 | query |
| I038 | tdhm | 员工信息查询 | query |
| I035 | tddag | 险金计算器 | query |
| I129 | tdcbr | 实际纳税回盘 | tax |
| I124 | tdcaq | 累计附加扣除回盘 | tax |
| I123 | tdcap | 新个税回盘 | tax |
| I086 | tdca | 员工社保报增申请 | report |
| I083 | tdac | 协议信息变更申请 | approval |
| I082 | tdab | 协议续签终/中止申请 | approval |
| I071 | azbb | 个人基本信息变更 | query |
| I068 | azba | 个人基本信息维护 | query |
| I067 | azad | 单位信息查询 | approval |
| I063 | tdiw | 省医保退休补缴 | query |
| I051 | tdhc | 工资查询 | query |
| I046 | tdhff | 提交审核信息查询 | query |
| I041 | tdhaa | 工资发放查询 | query |
| I037 | tdhq | 协议单元查询 | query |
| I032 | tddab | 工资账号维护 | query |
| I025 | tddb | 导出应发工资名册 | salary |
| I023 | tddf | 工资细项模板维护 | query |
| I022 | tdgj | 险金户信息 | approval |
| I021 | tdgf | 个人信息更新 | approval |
| I020 | tdgi | 超龄退休提醒 | approval |
| I019 | tdgh | 最低工资 | approval |
| I018 | tdgg | 平均工资基数 | approval |
| I017 | tdgc | 报减异动期 | approval |
| I016 | tdgb | 社保参数 | approval |
| I015 | tdga | 所得税参数 | approval |
| I014 | tdbt | 应发工资花名册核对 | query |
| I010 | tdbo | 劳动合同终止查询 | query |
| I005 | tdbc | 员工信息变更申请 | query |

无前端承载档位(仅菜单/导入通道域):
| I048 | tdhac | 经营情况统计表（按单位） | (总表无锚·候甄别) |

注: ①通道实码系函数体全量提取·三证合一(菜单文档↔rowSetName↔setInteraction)对旧行为断言仍按协议§六执行, 本表为实弹排波底册
②registry 列「✗缺册」=REQ 实码不在 interactions.json(候选异常·申报候裁)「—」=纯前端/proc/wb 通道不适用
③灰置三分类依据=wb-dsf-tip note 文本+函数存在性·缺陷候选键=实弹排波重点核面
④排波计划: 见回执 250 §三.2(活键优先按页族分批 5-8 页/批·每批四断言全框架复制 247/249 模式)
## 排波计划(249 单§三.2·全面实弹铺开·每批四断言全框架复制 247/249 模式)

| 批 | 页族 | 活键规模 | 范围 | 框架 |
|---|---|---|---|---|
| W1 | approval.js GRIDS 族＋azaa/azab 专用路由 | 22 | **✅实弹全通(251 波·probe_write_W2.py 29 步 VERDICT PASS·commit 167ec88)**: tdgb/gc/gg/gh/gi/gj 新增/改存全通(发号 10000012-10000028·发号 pk 回填·批尾自管清场零残留)+azaa 门双态/saveUnitTree 修改腿+azab 门双态/PRC 变更修改腿(auditAb06 发号根修后)+TDGJ_add_probe 扩展面 soft 记录(AA03 无发号通路·候裁)+azba 哨兵双向可逆+回归双绿 21/21+107/107。**R-W1 对拍 ✅(263 波·266 收口·双侧真点全绿·终 VERDICT PASS 8/8)**: ①键册三证齐成文(work/ddcp263/w1_keymap.md·新旧 REQ 19 名全同名注册·零缺键)+②S 链 AFTER 快照 8 族全列落盘(pg_after_w1.json·dump_after 嵌入 W2·复跑 VERDICT PASS)+②O 链 ora_after_w1.json(probe_ddcp263_old.py 九腿 27/27×2: O1 TDGB/O2 TDGC/O3 TDGG/O4 TDGH/O6 TDGJ 真点·O5 TDGI 等价面·O7/O8 AZAA/AZAB store 直连等价面[azaa 页 init 确定性坏考据=getConstructTree 恒 200 空 body·doSave 不可达·PRC_CREATE_CHILD 同链跑通])+③w1_norm.py 终 VERDICT PASS 8/8(INPUT_DIFF 11 族输入面差异豁免册全附旧源实文·twin TDGJ/AZAA/AZAB pk 相等 PASS·其中⑥⑦⑨⑪=新侧校验缺口候裁)+④五步法报告 work/ddcp263/o_chain_w1_report.md(回执 266) | probe_write_W2.py+w1_norm.py |
| W2 | hz.js 合同域＋query.js 写键 | 26 | **✅A 层实弹全通(253 波·probe_write_W3.py 14 步 VERDICT PASS)**: tdab 续签腿 openXq/tdbContinue 全链(真发现第10根修后·新协议 >1e7 发号+atb903 月段序号生成+原协议 atb90p='0'+TB91 atb911='12' atb900 关联)+tdab 终/中止腿 openZz/tdbTerminate(TB91 atb91z 关联=运行时证据 19/19+atb913 文案预拼+atb90p='0'/atb90r='2')+hz pass(atc90p NULL→'0')+hz next(aaa201 202608→202609 数值断言)+hz push 门 disabled 态实拍(当月有 atc9w8='4' 行·enabled 态=代码语义 :283)+query/ip 深链接哨兵(第8真发现回归钉)+azba 哨兵+回归双绿 21/21+107/107。**余量**: hz 深流程族(回盘链 check/commit/公积金 fc/yy/省医保工伤 bj/gs/gzb)23 键=TC93 当月 0 行数据面不支持候批如实记; query.js ip save=onSave 零调用点 UI 缺(真发现候选候裁)。**R-W2 A 层对拍 ✅(267 波·双侧真点/等价面全绿·w2_norm 终 VERDICT PASS 8/8+pg-only 自测)**: ①页健康预检七页全 OK 零 init 断裂(health_probe.json·tdck 报增 pass/next 按钮 visibility:hidden 运行时双证=page_init :15/:25 setVisible(false) 旧端生产部署隐藏→新端 hz.js 按钮=隐藏键复活·等价面定案)+②键册三证齐成文(work/ddcp267/w2_keymap.md·九键三证含 tdhz=退休查询误挂纠偏→hz 页签正确对应=tdck_cont 一期 01-社保组.md:52+角色界面清单/派遣市医保·xq Update=saveWithOther 形态③证如实记)+③S 链升级版 probe_write_W3 14/14×复跑+AFTER 八面 pg_after_w2.json(bae 还原补丁入清场·fix_bae=N|N|N 断言)+③O 链 probe_ddcp267_old 全绿 O00-O9(七步实弹: O1 xq dialog 全门真点[确认框文案逐字+atb903 月段 HQL 2026120550+TB93 结算单元迁移 java:48 旧行为实证=探针 tb93 回迁课 838→0→838]+O2 zz 两段 saveWithOther[atb910 回填+atb91z=58202·程序化 showDialog 绕 cont HQL 门 838=门差异考据]+O3/O4 tdck doAjax 等价面[pass atc90p N→0/next aaa201 202608→202609·wire ria_pojo.do?method=simpleAjax beanid 在 body 形状记档]+O5 ip 读面真点+O6 azba 真点[六件必录墙 widget setValue]+AFTER 八面 ora_after_w2.json·批始重入 tb93 回迁+bae036 框架章还原)+④w2_norm.py 八家族 PASS(镜面对 R12-M tb91 bae/aae 章两侧同文自动·发号域分表族 tb90 1e7/tb91 5e7·输入面差异豁免册逐列开具: ⑧族 atb90aa[doChangeAtb90y setRequired=true 实锚]/必录 19 列/azba 五件+⑥族 atb90v[S 空串放行=校验缺口候裁]+atb913 文案时间部分+月段序号各自 max+1)+⑤五步法报告 work/ddcp267/(o_chain_w2_report.md·回执 268)。**搭车件**: ds.js nullable=false 全域族谱扫描成册(required_field_census.md·977 store 2458 必录字段+487 setRequired 调用点·第 16 族修复批完整输入面·⑧aaa983-986=widget 级同族定谳)。**三绿全鲜**: 267 前缀三日志 24/24+112/112+api_coverage 全 PASS。**真发现单独申报**: S 侧 tdab zz 入口缺 HQL 有效员工门(旧 doCancel :74-79 逐字·夹具 838)+azba/zz 必录族新实例(⑥⑧族 azba 五件/atb90v/atb90aa) | probe_write_W3.py+probe_ddcp267_old.py+w2_norm.py |
| W3 | salary.js 工资域 | 16 | **✅实弹全通(255 波·probe_write_W4.py 29 步 VERDICT PASS·复跑幂等)**: check 一键编制三步链(salarySetup 发号 atc930+PRC_TC93_CHECK bp2='0/…'+80% 最低工资门双态 verbatim·aa99 夹具行 aa992=2010→门值 1608)+PRC_TC93_COMMIT 提交(atc93p='1' ace10a='1')+撤销腿+结算确认 PRC_TC93_BATSHENHE_PASS/撤销双态门+tddg 模板下载 53 列双行头+bc62 保真 Excel 真上传+daoruTijiao 灌值(roster 重建模式: 预置键必变号·清场按域)+PRC_TC93_PASS 审核通过(tddg)+tddb 查询/名册弹窗(真发现第12根修后 atb930=单元键 2 行)/导出(PRC_修改工资细项模板)+tb90Store 大表翻页哨兵(929 行·页1→3)+tdix 按应发 lb=1/按实发 lb=2(tc93_pjgz gzze=gzys×pjgz 内部一致性)+刷新腿+tddx 补偿金计算(PRC_计算补偿金 13950=9300×1.5 算式面)+**门① generatedPks GRIDS insert 腿**(__state=new 无 atd040 行→UpdateExecutor new 分支发号 seq_td04 1450>地板+generatedPks 透传=PG 实发 pk·UI 无 insert 入口=API 层验证如实申报)+**门② 末页定位哨兵** td04Store_no 322 行 33 页翻页末页定位+修改腿(Object.assign(sel,form) 镜像 21060→21061+audit)+azba 哨兵+批尾夹具族全收(UNIT4 域八表+tc95+td04+aa99 全零)+回归双绿 21/21+107/107。**真发现 11**(seq_tc95_id 地板落后 max 10355 号=Excel 上传通道撞 pk_tc95_bp 实弹实证·setval 抬 1e7 段+seq_offset.sql 备案+探针 preflight 自愈)+**真发现 12**(tddbDlg 参数错位: 075 波把协议号塞 atb930=名册弹窗恒空·旧 tddb_dialog_export.js :63-65 实文按结算单元过滤→salary.js 经 v_ab01_tb90_tb93Store_Q 反查单元键根修)。**R-W3 对拍 ✅(269 波·O 链 run19 VERDICT PASS 36 步全绿·w3_norm 终 VERDICT PASS 13/13+pg-only 镜像自测 PASS)**: ①健康预检七页 OK(probe_ddcp269_health.py·无 init 断裂·E4 未触发)+②S 链 29 步 VERDICT PASS 复跑幂等+pg_after_w3.json 12 面(268 已报段落本波汇总)+③O 链 probe_ddcp269_old.py 十腿 36 步全绿(run1-19 十九轮全证据链·批始重入 12 域备份先行 work/ddcp269_auto/·O2 CHECK/COMMIT 三态含 80% 门拒态「小于最低工资的80%」:5779 逐字·O3 结算确认+撤销门双态+物理删 :3191-3194 DELETE 实锚·O4 TC93_PASS 真点 atc93p='0'·O5 导入提交 roster 重建真点预置 B 行变号·O6 tddb 四门链+AA90 门双态文案逐字·O7 平均工资双键 9300/3100+8700/2900·O8 tddx 补偿金三道门[atd04c 码表/aae002/bbb001 -30050 元数据校验]+insert/修改/确认全腿·O9 azba 哨兵·O10 终态零残留 12 表)+ora_after_w3.json 12 面+④w3_norm 13 面 PASS(豁免册逐列附旧源实文: 关联列发号域/R12 章面 InteractionParameterUtil:73/tddx 确认面 O-only/tc95 头行落表=**S 模板首行落表 a1-a51 通道面**/初始化面 atc93ad=旧 PRC_工资导入提交 NVL 落 0 body :2738+:2741-2742 DELETE+INSERT 重建实文 vs 新 roster 初始化集无 ad=TdRosterCases.kt :57-86·数值消费面全 COALESCE 等价·**候裁=新 roster 补 atc93ad=ZERO**)+⑤五步法报告 work/ddcp269/o_chain_w3_report.md(回执 270)。**真发现单独申报**: jsid_pass_1「不校验最低工资限制」键新端无对应(旧 doPass1 :27-71 无 80% 门·候裁)+死支族两件(doCheckDeSelect :15/atc9p4 :65-69)+doDel 第 4 参误传+doCommit 死读(考据记档无行为影响)+atc93ad 初始化面(候裁)+**wire 500 旁响零申报**。**三绿全鲜 269 前缀三日志**。实弹课十四门入报告 §五(dmp 重建窗口恒行 01:30-03:30 不起长探针·O8b NO-ROW 真凶=aae036 当日窗 diag wire 定谳·sync upsert+dedupeKey 语义=清场窗口安全形制) | probe_write_W4.py+probe_ddcp269_old.py+w3_norm.py |
| W4 | audit.js 审核域 | 11 | tdbd 批量审核通过/不通过/撤销合同终止/错误数据删除＋tdae/tdad | probe_write_W5.py |
| W5 | jishu.js 基数统计域＋yue.js 市医保 | 16 | 12 键基数族＋yue tj06 生成明细线 | probe_write_W6.py |
| W6 | tax/money/special/imports/social/insure/yy/calc/change 余量 | 余 | 税务校验/提交/生成报盘·三银行到账·专项五路·条件灰置 20 键门行为全验证 | probe_write_W7.py |

排波七律(每批): ①真实 DOM 点击(trusted event) ②四断言=REQ verbatim(__reqs)＋PG 行差(DSN in-shell)＋UI 复查＋audit 留痕与白名单外零写对账 ③夹具标记列自管清场(同步 UPSERT 无删除语义=249 真发现·批始重入＋批尾 DELETE) ④fail-fast ⑤审计列回填避让(aae019 系 DC 覆盖=不可作标记) ⑥BigDecimal 尾零断言放宽(includes) ⑦条件灰置键须验证门行为(选中门/批次门双态)。

## 271 修复批#2(16 族缺口收口·六件修复·2026-12-09)

> 指导单 271(回执 272): W2/W3 两波 R 层对拍真发现六项收口。修复主体五件代码＋一件账注; 验收八条=probe_ddcp271_repair.py 12 腿真点(本节探针段)＋norm 三套复跑不回退(已跑·见 §271.4)。

### 271.1 六件修复总账

| 件 | 缺口(真发现出处) | 修复 | 旧源实文出处(铁律 10) |
|---|---|---|---|
| ① 必录族 UI 层 | W2/W3 对照表豁免册⑥⑦⑨⑪＋⑥'⑧'五族=新侧校验缺口候裁 | approval.js GRIDS.tdgi(required=aaa993/994/995)·GRIDS.tdgj(required=aaa033)·saveAz abRequiredCheck(AAB_REQUIRED=[aab00a,aab301,aab019,aab020,aae006] 五件)·saveAzab 同款·query.js azbaSave(AZBA_REQUIRED=[aae00c,cab299,aac013,aae00p,aae00r] 五件)·tdab xq atb90y/atb90aa 联动必录(件①⑥'⑧')·zz atb90v 必录(tdbTerminate 门) | 旧 ds.js nullable=false 全域族谱(267 波 required_field_census.md·977 store/2458 必录/487 setRequired); azba 五件=旧 azba_cont.jsp widget detailValidate mbox 实证(267 族谱⑧); cab299 文案权威=az/b/a/ac01Store.ds.js label「现户籍所在地」:176(az/b/c 带编码版才是「编码」·azba 页 include az/b/a 版·铁律 10 取材) |
| ② zz HQL 门 | 268 真发现: S 侧 tdab zz 入口缺 HQL 有效员工门 | approval.js openZz :424-439 前置两步等价门(tb93 by atb900 收 atb930 集→tc90Store atb930__in+atb90r='3' totalCount>0 拦) | 旧 tdab_cont.js doCancel :74-79(HQL count!=0 即拦·夹具门计数 838 实锚·回执 268) |
| ③ atc93ad 初始化 | 269 候裁: 新 roster 初始化集无 atc93ad(旧 NVL 落 0) | TdRosterCases.kt :73 初始化集补 `"atc93ad" to BigDecimal.ZERO` | 旧 PRC_工资导入提交 NVL(atc93ad,0) body:2738＋:2741-2742 DELETE+INSERT 重建实文(PKG_工资发放 body) |
| ④ jsid_pass_1 键 | 269 真发现①: 「不校验最低工资限制」审核键新端无对应 | salary.js tddg 模板补第三审核键(v-if 次第='1' 才现·tddgPass1 查重拦+PRC_TC93_PASS) | 旧 salary_dialog_compute.js jsid_pass_1 doPass1 :27-71(无 80% 门=与 jsid_pass 分工·查重 atc900+aae001 年窗 filter) |
| ⑤ aae211/236 章处置 | 269 豁免注记「旧不盖章=增量章」 | **翻案定谳=忠实非增量**(§271.2)·w3_norm 豁免册两处勘误注记已改 | §271.2 三证 |
| ⑥ bae036 框架章账注 | 253 课: 旧框架交互保存自动盖 DB 当日·新 API 面不盖 | 账注(253/261 波已在案·TdaProtocolCases.saveAgreement bae 六件补丁=裁 2 落地)·本批复核无新增代码 | 旧 tdad_dialog_xinqsh.js resetForm :62-69 BAE 六件预盖 getUserInfo 实时+BAE036=DB 时间(#15/#14 台账) |

### 271.2 件⑤ aae211/236 增量章结论翻案定谳(269 勘误申报)

269 波结论「旧 PKG_工资发放/PKG_IMP 全文 AAE211/AAE236 零命中→新端 11 写面盖 aae211/aae236=增量章」——**取材面不全, 结论翻案**。写章者不在两包体内, 是**独立过程 PRC_SALARYCOMPUTE_SH**(269 考据只 dump 两包体=负向断言取材面教训)。三证合一:

1. **user_source 实文**: PRC_SALARYCOMPUTE_SH :175-186 `IF P_APCODE='1' THEN UPDATE TC93 SET ATC93P='0', AAE211=PRM_AAE011, AAE217=PRM_AAE017, AAE236=SYSDATE, AAE219=PRM_AAE019, AAE220=PRM_AAE020, AAE222=PRM_AAE022 WHERE AAE001=... AND ATB930=...`(DbSrc211.java 全文 dump 在册);
2. **运行时证据**: .60 生产 TC93 1223649 行 aae211 非空 1182920=96.6%·aae236 非空同率; 样本(liuxch·2026-12-08 时间戳)=现网在写(DbAae211.java 输出); 全库 user_source 含 AAE211 对象九件(PKG_RCPQ/PKG_RCPQ_FZ/PKG_保险人员增减/PKG_财务/PKG_费用结算/PKG_缴费基数/PKG_派遣批量导入/PKG_数据转换/PRC_SALARYCOMPUTE_SH);
3. **新旧语句逐列同构**: 新 TdWageCases.kt :148-152 salaryComputeSh UPDATE 逐列对照(ATC93P='0'↔atc93p='0'·AAE211=PRM↔aae211 参数·AAE236=SYSDATE↔aae236=now()·五审计列同)=**忠实非增量**。

另两写点: PKG_费用结算 :9475-9485(AAE214='1' 确认面)/:9726-9734(AAE214='0' 撤销面)→新 TdSettleLegs :118/:238 忠实镜像(本批复核)。**防复发规程**: 负向断言(「旧全文零命中」)取材面必须全库 user_source 非"两个包体 dump"(DbSrc211 全库 GROUP BY 查询即标准形制·已入 271 探针 S0 断言面)。w3_norm.py 豁免册 aae011 两处注记已勘误(「语义判读由『增量章』改判『忠实』」)。

### 271.3 文案逐字对照表(S0 断言 26 条·机读面=probe_ddcp271_repair.py s0_static)

| # | 新文案 needle(approval.js/query.js/salary.js) | 旧源出处(file:line) |
|---|---|---|
| 1-5 | tdgi 必录三件[女超龄年龄（周岁）/男超龄年龄（周岁）/最大年龄（周岁）] | field-zh.js aaa993:253/aaa994/aaa995＋旧 tdgi_dialog.js required |
| 6 | tdgj [公积金账号] | 旧 tdgj_cont.js aaa033 必录 |
| 7-11 | azaa 五件[单位编号/所在地区划/单位性质/经济类型/单位所在地] | 旧 azaa_dialog.js AB_REQUIRED |
| 12 | azaa 门「输入不合法，请核查!」/「【单位编号】不能重复！」 | 旧 azaa_dialog.js doSave regex+唯一性 |
| 13 | azaa 协议门「单位已经签订了有效的派遣协议,请至【单位基本信息变更】模块进行修改!」 | 旧 tdab_cont.js doCancel 同源文案 |
| 14-15 | azab 门两件 | 旧 azab_dialog.js |
| 16 | azba 五件[手机号/现户籍所在地/招工性质/用工性质/是否海外人员] | 旧 azba_cont.jsp widget detailValidate mbox(267 族谱) |
| 17 | zz 门「该单位派遣协议下存在有效的派遣员工信息，不能进行终/中止操作…」 | 旧 tdab_cont.js doCancel :74-79 |
| 18 | zz confirm「是否确定终/中止该单位的派遣协议信息。」 | 旧 tdab_cont.js :86-93 |
| 19 | xq [是否代发工资]/[代发情况] 联动必录 | 旧 tdab_dialog_xinq.js doChangeAtb90y setRequired |
| 20-26 | pass_1 查重「年终奖一年度只能发放一次!」/审核成功文案/atc93ad 断言面等 | 旧 salary_dialog_compute.js doPass1 :27-71 |

(最终逐字以探针 run 输出为准·本表=S0 断言索引, 全 26 条 needle↔src 对应见 probe_ddcp271_repair.py S0 段注释)

### 271.4 norm 三套复跑(271 改后·不回退实证)

- **w3_norm 真跑**: VERDICT PASS 13/13 diffs=0(pg_after_w3.json 由 probe_write_W4.py 29/29 复跑刷新·atc93ad 服务端新值已入照)。**预期变化申报**: FILL_tc93.atc93ad 由 exempt(269 豁免册)转 **same(R5 等值)**=件③修复的直接对照实锚(ORA NVL 落 0 body:2738 ↔ 新 roster ZERO 等值)。
- **w3_norm pg-only 镜像自测**: VERDICT PASS 独立落 w3_norm_verdict_pgonly.json。
- **w1/w2_norm**: 本批注记编辑零回退(--pg-only 镜像自测 PASS 双双留痕)。
- **搭车课(探针自备)**: W4 哨兵腿被件① azba 五件必录门拦(哨兵人 aac001=16654 五件全 NULL→保存零请求)→哨兵人五件幂等自备 UPDATE 入 probe_write_W4.py 恒行(测试行补值·边界放行)。

### 271.5 探针真点(验收①②③④⑤实拍·probe_ddcp271_repair.py run10 钉板)

**终 VERDICT PASS=55 FAIL=0**(49s·work/ddcp271/probe271_run.json·run1-10 十轮迭代全证据链 probe_run*.log)：

- **验1 必录族逐键**: S3 tdgi[女超龄年龄（周岁）]全角括号逐字+aa99 零写·S4 tdgj[公积金账号]+aa03 4→4/有账号 3→3 零写·S5a-e azaa 四腿([所在地区划]数据不可为空=ds label 实文/「输入不合法，请核查！」半角叹号/【单位编号】不能重复！/协议门「单位已经签订了有效的派遣协议，请至【单位基本信息变更】模块进行修改！」零写)·S5f azab 两门·S6 azba[手机号]+存量行 aae00c 复核零写·S10 xq 三腿([是否代发工资]/[代发情况]联动必录+否 disabled 联动真点)·S8 zz atb90v[终/中止解除原因]门拦零写；
- **验2 zz 门**: S7b 门拦文案逐字(该单位派遣协议下存在有效的派遣员工信息…)+dialog 不开+零写；confirm 文案真点在 S8；
- **验3 atc93ad**: S2 roster 行 PG 实查 distinct=**"0.00"**(numeric(18,2) 落库 scale·旧 NVL(…,0) 同 scale)按值判=0——TdRosterCases:73 修复实证；
- **验4 jsid_pass_1**: S11a v-if 次第='1' 显/'2' 隐真点·S11b 双夹具行在网·S11c 查重拦「年终奖一年度只能发放一次！」atc93p 恒'1,1' 零写·S11d 低值(atc93aa=500<80% 基线 1608)过审「审核通过保存成功！」+atc93p 翻'0'=**无 80% 拦实证**(doPass1 :27-71 有意行为·270 裁定二)；
- **验5 服务级不加严**: S9 API 裸调空 atb90v→terminated.atb910=50000842 回填+atb90r='2'/atb90p='0'+tb91('14','2') 行+清场恢复(tb90 还原'3'/NULL/1+tb91 删+tc90 回'3')；
- **验7**: S12 批尾清场(先清后断)UNIT5 六表全零+存量行复核(U0 aab00a/aab301/U1 aab00a/person aae00c/aa03 计数全恒)·S13 audit delta=1(仅 S9 API 直调 interaction 通道·门拦腿零请求零增量·如实申报)·Z pageerror 零=**wire 500 旁响零申报**。

**实弹课六门**(run1-10 迭代·入探针注释): ①tb91.atb900=varchar 引号包裹(atb91z 反为 numeric·263 课④的 271 版)②row_to_json(非 row_to_jsonb)③ElMessage 3s 生命周期+腿间 <3s 三连坑(run3 残留命中/run4 差分快照晚于弹窗/run9 mark 计数被旧消息 detach 回落绕过 1→0→1 永不超)——终形=**计数+快照文本双条件**(count>mark 或 末条文本∉mark 时刻快照集·腿间文案互异前提)④numeric(18,2) 落库 scale 断言按值判⑤探针选值禁撞自夹具(20991299=夹具 ab01.aab00a→20991999)⑥批尾清场段必须有(夹具本体 DELETE 只在批始=滞留；S12 改先清后断)。

## 273 批 W5 前向波(jishu 12 键+yue tj06 线 16 键·O 链钉板+垫付族翻案·2026-12-09)

键册=work/ddcp273/w5_keymap.md(16 键三证·S 链 probe_write_W6 30/30+O 链 probe_ddcp273_old
33/33 run11/12 幂等钉板+w5_norm 单行族 9/9+many O7 4v4+pg-only 管线 PASS)。五步法报告=
work/ddcp273/o_chain_w5_report.md(对照表 per 键族+真发现 11 项)。

### 273.1 指导方三点留意闭环

- **①取消回滚跨年误伤实测**: A97I/A97I2 相邻行对(同 atc900 跨年 2026/2025)——通过态
  AA97 SET WHERE AAE001=SUBSTR(AAE002,1,4) AND ATC900(:4569-4575)邻行不动 4400; 取消态
  WHERE ATC900 无 AAE001(:4783-4787)邻行同改 5100=旧端原生不对称·新端 Jishu5Tc0aCases
  .shenhe:379-440 同构忠实复制·「忠实=无影响」不成立。
- **②shenhe 固定尾串**: 文案恒拼 :4821-4823 成败同尾串(通过 1条/0条+拦截 0条/1条 全串
  各拍)·E_EXCEPTION 吞并 appCode=1(:4811-4817)·OTHERS「垫付失败」copy-paste :4833。
- **③下限托底孤儿 proc 双死支**: 键册节记档(266 azaa 先例法)。

### 273.2 垫付族六线全进(翻案定谳·取材面不全勘误自报)

O 链初版(run8 前)曾判「市医保 TJ0C/市公积金 TJ0E 不进垫付族」——**只 sed 各垫付支前半段**
之祸(医保垫付=650 行双支过程 :10139-10788·'22' 市支 :10501 区段; 公积金 '42' 市支 :11663
区段)。回源全支+Yueqk6Cases.kt:17 头注('21' 省 TJ0B+'22' 市 TJ0C)同构互证翻案: **六线
月情况确认(AAEZZZ='1')后全进垫付族**(11←TJ0A/21←TJ0B/22←TJ0C/31,32←TJ0F/41←TJ0D/42←TJ0E)。
O 链补前置三线(市医保 :2249/工伤 :5495/市公积金 :4459 月情况+确认 TJ0C/F/E)后拍出
11/22/32/42 四行·与 S 链 s14(11/22)交集行同构。norm 初版「ttype=22 S-only 真发现」作废。
铁律 10 负向断言取材面恒行(全库全文非片段)再证。

### 273.3 实锚与实弹课

- 核对态语义非同构: 社保版恒 '3'(:1431)vs 公积金/工伤版基数变化 CASE(:2584 区段)——
  变化形夹具四线 '3' 实证·等值形分支双侧未布置=未验证如实记。
- 拦截门属地分支: TJ0D1(市 '99')/TJ0E1(省)由 tc0a.AAA020 定——run4 实弹课: 夹具误插
  市表而属地=省码→门空转 aae114 照常翻 '1'(改插 TJ0E1 后拦截态拍出)。
- TJ0A/TJ0A1 确认标志分列(汇总 AAEZZZ :8081-8089/明细 AAE013 :8102-8106)·月转款确认
  TABNAME 白名单(tdcaz_cont.js:165)。
- 模板生成判据: ATC905 出窗 AND AAA303 在窗(:3547-3621)——aaa303 出窗行不生成(run3 课)。
- 漏登原因(未申报×4 proc·指导方指名): 登记面口径=cont.js setInteraction 实挂主锚, 未申报
  族=dialog view2 page_init 加载即生成(tdcq_dialog_view2.js:12·无独立菜单按键)→按键扫描
  漏收。防复发: page_init 直调族按宿主页签登记+备注加载即生成。
- 实弹课五门: ①分支过程必读全文再下负向结论②dump 时刻语义(统一尾段 dump=终态·生成态
  判据列归后续腿族判)③生成类对拍须补齐全前置链④ORA 列名禁猜(TJ0A=AAEZZZ 非 AAE013·
  user_tab_columns+回源 UPDATE 双证)⑤dump expect 禁硬编码行数(expect=len(实测))。
- wire500 旁响申报: 1 次 ia_gearcache 代码表缓存(页 init 伴随·非业务端点)·pageerror=0·
  批始/批尾双清场 26 表零残留·三绿全鲜 273 前缀 24/24+112/112+api_coverage。
