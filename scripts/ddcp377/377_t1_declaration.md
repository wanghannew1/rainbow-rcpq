# 单377 T1 判定域申报件（CC-7 双浏览器五域竞态探针·先报桥后实施·段报同文直报）

## 1｜浏览器形态

- **Harness**＝现有 ui345/ui347/e2e 族同形：playwright sync_api + chromium + viewport 1600×1000 + `#pane-*` 页签选择器 + `.el-message` toast 断言 + `pg.on("request")` CAP 面（ui345 形制延续）。
- **双会话**＝**双进程形**：`multiprocessing` spawn 每子进程独立 `sync_playwright()` 实例＋独立 `br.new_context()`（同一 chromium 安装、两隔离 context＝内存/localStorage 隔离，非两 profile 非双浏览器安装）——sync API 非线程安全（每线程须独立实例、共进程双线程易 greenlet 崩）故取进程隔离=确定性安全形。
- **同步发射**＝进程间 `mp.Barrier(2)` 对齐后各自真点击；发射后各子进程回读服务端 `wb_audit_log.aae036` 时戳＝**真实发射间隔证据**回传主进程聚合（如实记录，不虚称同秒）。
- **降级面**（单文 §三 预授权）：浏览器层若无法确定性对齐，该域以浏览器层「贴近双击节奏」实测＋375 脚本级同秒证据（cc3_post_race375 run2 在案）合并判定，如实记录发射间隔。
- 操作员切换＝真 UI 路径：index.html:69 `el-select`（store.oper·value-key aae011）每 context 各切到各自夹具操作员。

## 2｜五域判定表

| 域 | 触发入口（页面/操作链·已实锚） | 并发形 | 预期防线行为 | 预期 UI 可见面 |
|---|---|---|---|---|
| **D1 tj016 同秒双存**（案R 面） | query 页 na 页签「开 始 计 算」键（query.js:1954 `@click="naTj()"`·:902 POST /proc/PKG_RCPQ_TJ.PRC_WARM_SUGGESTION `{prm_aae011}`）·**如实注记：页签激活/深链接进 na 即自动算一次**（:1683/:1691 旧 page_init 照搬）＝每会话进页自带 1 发射，audit 账法按窗口如实分记（2 自动+2 Barrier 点击） | 双会话双进程 Barrier 同秒各点一次 | 双成 tj016 id 互异；若真同秒撞 PK，败者 ~1.1s 自动补位成（案R 重试·服务端无感）·375 脚本级同秒证据在案 | 成功无弹窗（旧同态）·8 计数回填刷新；busy loading 等响应中＝重试对用户不可感知（如实记录感知形） |
| **D2 atb903 双提交**（案A 面） | approval 页 tdaa 页签：新建键（newTdaa approval.js:462）→填夹具 form（字段值=375 P2 interaction 载荷同源 UI 逐字段落值·若门拦如实申报调形）→「提交」键（tdaaSave('commit') :464-466 REQ-tdaa_cont-Commit） | 双会话双进程 Barrier 同秒各提交一份 | 双成·atb903 互异（审计+DB 对拍）·golden 报文零外泄 | 各会话 `ElMessage.success「已提交到审核 (doCommit)」`×2 |
| **D3 aab00a 双开新单元**（案A 面·**取号不落存**） | approval 页 az 页签单位树→选夹具父行→「新增」键（newAz approval.js:244 门 :237-241 先选行）→GET /wb/azaa-next-aab00a→form.aab00a 显码（:249-253） | 双会话双进程 Barrier 同步各点新增 | 两码互异（**有意差异**：旧系统同秒同号·375 已收口）·仅序列 +2 | 各表单回填不同 8 位码（DOM 读值对拍）；**取号后取消不保存＝零业务行写**，双取消收尾 |
| **D4 baz001 双推送**（裁4 面） | hz 页：kind 切至 375 P4 同形值（smedical·回盘推送）ym=夹具月 209912→「推送」键（push hz.js:39-50 POST /wb/hz/push `{ym,kind,aab001,aae011}`） | 双会话双进程 Barrier 同秒各推同组 | 双成·组内序号 1/2 连续互异（advisory 事务锁后 max+1）·对照组（他组/他类）不受扰 | `rp.log`「已推送 N 人」文本+DB 对拍 |
| **D5 重复提交**（CC-4 面） | 同会话（单 context）快速双击 D1 同键「开 始 计 算」＝同操作员同 URI 同 body | 同会话贴近双击节奏（双击间隔实拍如实记录） | 一放一拒（-30051）＋随后顺序双发双过（C2 UI 版）·audit `dedup:reject` 行恰 1 | 错误 toast「**操作正在处理中，请勿重复提交**」verbatim（api.js:32-36 appCode!==1→throw errMsg→naTj catch `ElMessage.error` query.js:903） |

## 3｜会话凭据形

- 双夹具操作员 **900375002 / 900375003**（9e7 域）沿用 375 形：sys_org_user_unit 夹具行 S0 按操作员精确清再插（375 课⑥ aae011 无 UK 形）·零真实账号。
- 每 context 经 index.html:69 下拉真切换；audit 闸＝各域留痕行 aae011＝各夹具操作员。
- D3 为 GET（CC-4 dedup 不涉 GET）·双会话仍各用独立操作员＝口径统一，如实注记。

## 4｜回退面

- 夹具显式键域 **1073770000-1073770999**（发号域>1e7）·隔离月 **209912**（375 形沿用）。
- S0 重入自清（aae011 精确清+键域谓词）＋S9 九域 SWEEP 自产面完整覆盖＋audit 对账（名义 vs 实增·D1 自动算如实分记）＋seq 只进不退谱系（atb903/aab00a/baz001 对照 baz002/tc9w2 消耗如实分记）＋audit 留痕不清场。
- **run log 禁覆盖**（375 立制）：每域独立 log `work/ddcp377/377_cc7_D{1-5}_run{N}.log`＋`@时刻` 命名·废跑保留不覆。
- 凭据 env 必取形（新 py 勘A 形）·本批预期**产品面零改动零 DDL**（T3 结构冻结预期与 376 后态逐行全等）·若探针发现需改动先申报候裁不顺手改。

——候指导方照准后动真弹（4h 无复核视为照准可先走·如实注记）。
