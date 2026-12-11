# 382 批：新旧系统同数据源对比实测（2026-12-12）

用户直令「用部署的新系统和旧系统对比实测」。旧=.70:8080 东软 Tomcat（DB=Oracle .60 ccrcpq），
新=.70:18080 彩虹 app（DB=PG .70 同步镜像）——两侧同源数据（.60 与镜像），对比=行为面对拍。

## 四面对照结果（终态 13 PASS / 2 已定谳形制差 / 1 旧环境死）

| 面 | 件 | 结果 |
|---|---|---|
| Face1 门面 | 旧 login 200/6ms、新 / 200/69ms | 双活 |
| Face2 险金 | 计算险金 12 例（6 零费率+6 真实费率 201801-202001）33 字段对拍 | 10 例全等 + **2 例 aaa303 旧NULL/新0**（有意差异，见下） |
| Face2 取日 | PRC_GET_ATC90D ×5 | **旧全灭**（ORA-06508·.60 环境损毁）新 5/5 正确 |
| Face3 统计 | FUN_工资表 2474+2911 行×21 字段、FUN_管理费分项明细汇总 13 行×14 字段 | 113,085+182 字段对**全等** |
| Face4 数据 | 153 表行数（另 log，work/ddcp380/380_face4_countparity_run1.log） | 147 精确等 + 6 新侧纯增量（种子/迁移件，有账） |

## 本批逮住的真缺陷（已修+双侧复验）

**InsuranceCalcEngine.ratesByEmployee 工伤率 AA03 支 join 伪迹**：`a.aaa030::text = b.aaa030::text`
——aa03.aaa030=numeric(38,10) 渲染 '1.0000000000'，ab01.aaa030=numeric(6,0) 渲染 '1'，文本不等
→ 历史月（<202203 市医保）工伤率恒丢（atb90n/atb90nj 归 0 → bba004/bba000/bba200/atc9eh 连锁差，
201801 样本旧 3.11/新 0 实锚）。姊妹实现 TdSettleRate.rates() 同 join 即裸数值等值（一直正确）。
修复=对齐之。**11 月黄金对照 140/140 未能逮住的原因：金测样本全用现代月（≥202203），
AA03 支 ym<202203 才走**——历史月实弹对比是唯一触发路径。

## aaa303 有意差异定性（铁律10 回源实文）

.60 包体 PKG_人才派遣公共 L616-637（user_source 实文）：tc0a 查无 → R_AAA303:=0（L624-626），
L628 门 `IF R_AAA303 > 0` 才赋 REC_TC01.AAA303 → 零基数者初始 NULL 贯通 OUT；旧侧每处消费
均套 NVL(x,0)（L634/643…）。新侧 Tc01 全 BigDecimal 非空、以 0 表「无基数」。算术面恒等，
仅 OUT 形制差（旧空/新 0.00）。

## .60 环境事件时间线（非本桥所为——本桥全通道只读）

- 01:59:16-27 表 TC90/TC01/AA97 last_ddl（环境侧活动；**AA97 的 AAA97G 列自此缺失**，PG 镜像有此列）
- 02:00:29-30 三包 spec 重编 sweep；02:01 包体自动重编失败（视图 SYS_ORG_USER_UNIT /
  V_AB01_TB90_TB93 当时坏）
- 03:25:48-49 两视图翻 VALID；PKG_RCPQ_HM 包体重编仍死（AA97G 缺失=结构性）
- 03:28:46 / 03:29:06 本桥只读调用触发 PKG_人才派遣公共 / PKG_RCPQ_TJ 包体自动重编→翻 VALID
  （险金/FUN 复活）；PKG_RCPQ_HM 待列恢复才能活
- 03:30 dev 夜同步完成（只读）；03:38 新 jar 修复件双侧部署复验

## 文件

- `Cmp70Ora.java` — .60 旧真值提取器（GET_ATC90D/计算险金匿名块/FUN 管道表函数 SELECT 形·逐例容错）
- `cmp70_380.py` — 双侧四件 discover 探针（旧经 replay2 通道·OUT 形过程/表函数通道限制如实申报）
- `cmp70_diff.py` — 旧真值 vs 新 /proc 差分器（数值容差 1e-6）
- `380_ora_truth_run2.jsonl` — 旧侧真值 5422 行（atc90d×5 错误例+险金×6+工资表 5385 行+管理费 13 行）
- `380_ora_truth_xjj2_run1.jsonl` — 真实费率险金样本 ×6（201801-202001）
- `380_cmp_diff_run1.log` — 修复前差分（工资表/管理费全等·险金 4/6·真实费率组 1/5=缺陷实锚）
- `382_cmp_diff_final.log` — 修复后终态（13 PASS/2 形制差）

## 配套工具（scripts/db/Db*.java，.60 取证工具箱）

DbArgs(user_arguments 签名)/DbErrors(user_errors 编译错)/DbObj(对象状态+last_ddl)/
DbCols+DbCols2(列存在性/全列)/DbSrc+DbRange(user_source 行抽取/行域)/DbQ(任意只读查询)/
DbMeta(管道函数输出列名)/DbTry/DbTry2/DbTry3(调用触发重编试探/险金真值提取)。
JDK8+ojdbc14（rainbowpq 仓 lib），ORA_PASS=ccrc env 注入，全部只读
（唯 DbTry/DbTry3 的计算险金调用=纯计算过程无写面，黄金对照先例同形）。
