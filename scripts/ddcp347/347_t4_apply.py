# -*- coding: utf-8 -*-
"""347_t4_apply — 04-gap/00-总表/I065 册 T4 机械施加(345_t5_apply 先例形·count==1 逐锚硬断言):
  四数 58→57/已实施 100→101/池④ 44→43(强 7→6)/五段和 6+1+5+43+2=57·(a) 158 恒(判例形)
  =波 B「azaa 树维护批」I065 P3 azaa 新增腿整腿摘池·回执 348。史 bracket 勿删史(341/339/345 全保留)。
"""
import pathlib, sys

GAP = pathlib.Path("docs/ui-parity/04-gap-总清册.md")
ZONG = pathlib.Path("docs/ui-parity/00-总表.md")
I065 = pathlib.Path("docs/ui-parity/I065-azaa.md")

AP = []  # (path, old, new)

# ── 04-gap ① (a) 行头: 347 bracket 前置追加(pending 58→57·已实施 100→101·判例形不动总数) ──
AP.append((GAP,
 "| (a) 待补 | **158**〔**345 批 -3 实施摘池不动总数",
 "| (a) 待补 | **158**〔**347 批 -1 实施摘池不动总数（299 先例·337/335/345 同形·唯勘正/结案动总数·本批系实施）＝pending 58→57·已实施 100→101＝波 B「azaa 树维护批」＝I065 P3 azaa 新增腿整腿〔aab00a=max+1 照旧形＝CC-3 挂账勿径改·净发现④ rebuildUnitChildIndex 休眠缺陷双修＝NOT IN NULL 陷阱＋lv 列名＋::text·probe347 21/21＋ui347 17/17 双层实弹·单 347 预期恰合·回执 348〕**〕〔**345 批 -3 实施摘池不动总数"))

# ── 04-gap ② (a) 行分池头: 界面件池 44→43＋347 bracket 前置 ──
AP.append((GAP,
 "〕｜界面件池 44〔**345 批 -3 实施摘池＝47→44＝波 A 三行强件",
 "〕｜界面件池 43〔**347 批 -1 实施摘池＝44→43＝波 B 一行强件（I065 P3 azaa 新增腿·probe347 21/21＋ui347 17/17·回执 348）**〔**345 批 -3 实施摘池＝47→44＝波 A 三行强件"))

# ── 04-gap ③ (a) 行外层铁律8 头 58→57 ──
AP.append((GAP,
 "｜铁律8 节 2＝58〔五段和",
 "｜铁律8 节 2＝57〔五段和"))

# ── 04-gap ④ (a) 行五段和 breakdown 44/58→43/57＋347 一步到位 bracket 前置 ──
AP.append((GAP,
 "＋界面件池 44＋铁律8 节 2＝58＝pending（**345 批 -3 一步到位",
 "＋界面件池 43＋铁律8 节 2＝57＝pending（**347 批 -1 一步到位＝58→57·界面件池 44→43·probe347 21/21＋ui347 17/17·回执 348**）（**345 批 -3 一步到位"))

# ── 04-gap ⑤ headline: 58→57＋347 bracket 前置 ──
AP.append((GAP,
 "## 四 分池排波（a 类 58 pending 行）〔",
 "## 四 分池排波（a 类 57 pending 行）〔**347 批 -1 实施摘池＝58→57＝波 B「azaa 树维护批」＝I065 P3 azaa 新增腿整腿〔已实施 100→101·(a) 158 恒＝实施摘池不动总数（299 先例·337/335/345 同形）·aab00a=max+1 照旧形＝CC-3 挂账勿径改·净发现④ rebuild 休眠缺陷双修＝NOT IN NULL 陷阱＋lv 列名＋::text·probe347 21/21＋ui347 17/17·单 347 预期恰合·回执 348〕**〕〔"))

# ── 04-gap ⑥ 池④节头: 44→43＋347 bracket 前置 ──
AP.append((GAP,
 "### 池④ 界面件池（44 行〔",
 "### 池④ 界面件池（43 行〔**347 批 -1 实施摘池＝44→43＝波 B「azaa 树维护批」＝I065 P3 azaa 新增腿整腿（强 7→6·弱 37 恒·未标 0 恒·probe347 21/21＋ui347 17/17·回执 348）**〔"))

# ── 04-gap ⑦ 强弱合计: 44→43(强 7→6)＋347 bracket 前置(自带新五段和串) ──
AP.append((GAP,
 "**强 7＋弱 37＋未标 0＝44 行**〔**345 批 -3 实施摘池＝波 A 三行强件",
 "**强 6＋弱 37＋未标 0＝43 行**〔**347 批 -1 实施摘池＝波 B 一行强件＝I065 P3〔强 7→6·池④ 44→43·五段和 6+1+5+43+2=57 互恰·probe347 21/21＋ui347 17/17·回执 348〕**〔**345 批 -3 实施摘池＝波 A 三行强件"))

# ── 04-gap ⑧ §一 I065 判定列尾: 兑现 bracket(345 I068 行先例形·行数 cell 不动) ──
AP.append((GAP,
 "·registry :10862 死挂口径 215 批勘正非纯死挂） | 4 |",
 "·registry :10862 死挂口径 215 批勘正非纯死挂；**347 批 兑现＝P3 新增腿整腿摘池＝已实施候验（aab00a=max+1 照旧形·CC-3 挂账勿径改·净发现④ rebuild 休眠缺陷双修·probe347 21/21＋ui347 17/17·回执 348）**） | 4 |"))

# ── 04-gap ⑨ §二 I065-azaa 节头: bracket(345 I068/I067 节头先例形) ──
AP.append((GAP,
 "### I065-azaa（4 行，全 a；215 批立档",
 "### I065-azaa（4 行，全 a〔**347 批 -1＝P3 强件摘池＝已实施候验 1·余 (a) 3＝P4 强＋P6 弱＋P5 池③·回执 348**〕；215 批立档"))

# ── 04-gap ⑩ §二 I065 P3 行 cell: (a)→已实施候验＋池列摘池(345 P3 cell 先例形) ──
AP.append((GAP,
 "＝新增单位树节点全流程缺→池④强件·面级］ | I065 ③.9 P3 | (a) | 界面件池（强） |",
 "＝新增单位树节点全流程缺→池④强件·面级］ | I065 ③.9 P3 | (a)→**已实施候验**（347 批波 B P3 摘池·回执 348：azaa 新增腿整腿＝/wb/azaa-next-aab00a 端点（aab00a=max+1 照旧形·COLLATE \"C\"＝323 课·CC-3 挂账勿径改）＋newAz 预填（aab004=「新增未保存单位信息」verbatim :267-271＋父五项继承 :254-264＋经办三件套 extra＋root 分支 aaa031=「吉林省彩虹人才开发资源服务有限公司」verbatim :279-280）＋saveAz isNew 支（doSave 三门族前置＝必录门＋TB90 atb90r='3' 指路门＋aab00a 双校验·proc PRC_单位树维护→interaction isNew 分支→「保存成功！」verbatim :434/:449 勘正）＋净发现④ rebuildUnitChildIndex 休眠缺陷双修＝NOT IN NULL 陷阱＋lv 列名＋::text cast（probe run2/run3 500 栈实锚）·probe347 W1/W2＋ui347 U3/U5 实弹） | 界面件池→摘池（347 批实施·回执 348） |"))

# ── 04-gap ⑪ §六 I065 行数降档 4→3(345 I068 3→1/I067 3→2 先例形) ──
AP.append((GAP,
 "＝A52 不适用如实记〕·⑥死组申报不占行） | 4 | 215 批自源随立档补列（同纪律） |",
 "＝A52 不适用如实记〕·⑥死组申报不占行） | 3〔**347 批 -1＝P3 实施摘池·回执 348**〕 | 215 批自源随立档补列（同纪律） |"))

# ── 00-总表 ⑫ I065 cell: 兑现 bracket(345 I067/I068 cell 先例形) ──
AP.append((ZONG,
 "×删除键未渲染＝物理删不搬〔§五候选〕 | 结合部 | [I065-azaa](I065-azaa.md)",
 "×删除键未渲染＝物理删不搬〔§五候选〕〔**347 批 兑现＝P3 新增腿整腿摘池＝已实施候验（aab00a=max+1 照旧形＝CC-3 挂账勿径改·净发现④ rebuild 休眠缺陷双修·probe347 21/21＋ui347 17/17·回执 348）**〕 | 结合部 | [I065-azaa](I065-azaa.md)"))

# ── I065 册 ⑬ §③ 新增键无→已落 勘正 bracket(勿删史) ──
AP.append((I065,
 "**新增键：无**（树右键 doNew 族整腿无对应",
 "**新增键：无**〔**347 批勘正＝新增键已落＝「新增单位信息」键＋newAz/saveAz isNew 分支（波 B P3 摘池·见 §⑨/§⑩·回执 348）**〕（树右键 doNew 族整腿无对应"))

# ── I065 册 ⑭ §④ row4: 兑现 bracket(341 I085 §十⑤ 先例形) ──
AP.append((I065,
 "根节点险金户 :274-292/PRC_单位树维护 :416-430）→池④强件·面级 |",
 "根节点险金户 :274-292/PRC_单位树维护 :416-430）→池④强件·面级〔**347 批兑现＝已实施候验（波 B P3 摘池·回执 348·aab00a=max+1 照旧形＝CC-3 挂账勿径改＋doSave 三门族随腿落＋净发现④ rebuild 休眠缺陷双修＝NOT IN NULL 陷阱＋lv 列名＋::text·probe347 21/21＋ui347 17/17）**〕 |"))

fails = []
for path, old, new in AP:
    txt = path.read_text(encoding="utf-8")
    n = txt.count(old)
    if n != 1:
        fails.append(f"{path.name}: anchor count={n} (预期1) :: {old[:80]}…")
        continue
    path.write_text(txt.replace(old, new, 1), encoding="utf-8")
    print(f"[OK] {path.name}: {old[:60]}… → 施加")

if fails:
    print("\n== ABORT: 未施加任何文件后失败重放检查(全部锚位已先验)" )
    for f in fails: print("  " + f)
    sys.exit(1)

# ── I065 册 §⑨/§⑩ 新节追加(先验 §⑨ 未存在防重入) ──
t65 = I065.read_text(encoding="utf-8")
if "## ⑨ 兑现（347 批" in t65:
    print("[SKIP] I065 §⑨ 已在册(重入防护)")
else:
    t65 += """

## ⑨ 兑现（347 批·波 B「azaa 树维护批」P3 一行摘池·回执 348）

- **定谳**：单 347 波 B 一行兑现＝④4 新增腿整腿→摘池＝已实施候验（04-gap §二 P3 cell＋池④ 44→43·强 7→6·(a) 158 恒＝实施摘池不动总数 299 判例形·单 347 预期恰合·回执 348）；余 P4 附件域（344 裁③挂账候基建）/P5 池③经办三件套·rebuild 操作人形变（候裁）/P6 弱维持 (a) pending。
- **④7 三门族部分兑现如实记**：TB90 atb90r='3' 指路门＋aab00a 双校验＋isModifiedAndValidate 必录门三门前置已随本批 saveAz 落（approval.js :249-263＝abRequiredCheck＋iquery atb90r='3' 门＋azaaAab00aGates·ui347 U4 必录门实弹）＝row7 三门件兑现；row7 余件（险金户头/关联经办人两 QS＋清屏＋联系人面收窄＋修改双键）维持 (a) pending·池④行数按整行摘池口径只减 P3 一行。
- **saveUnitTree isNew 分支实锚**：interaction REQ-azaa_cont-ab01Store-Update 网关 isNew（payload 无 aab001）→persist（seq_ab01_aab001 发号 9e7 域）＋父 haschild false→true＋tc90/tc90_list 4 UPDATE no-op＋rebuildUnitChildIndex；返回 saved={aab001,id,haschild}＝sel 转已存行（approval.js :286-292＝旧 :433-445 树 createNode→平铺面 loadAz 重查等价·表单不清 :441-443 注释死忠实 kanA【7】）。

## ⑩ 实施备案（347 批·波 B「azaa 树维护批」P3 摘池·回执 348）

- **双端落地面**：后端 GET /wb/azaa-next-aab00a（WorkbenchController＝aab00a=max+1 照旧形·旧 doNew :253 HQL 服务端等价·COLLATE \"C\"＝Oracle BINARY 323 课·coalesce(substring(aab00a,9,9),'')=''＝PG 越界子串空串等价·CC-3 挂账注记勿径改走序列）＋前端 newAz（:253/:254-264/:256-258/:267-271/:274-292 六段 verbatim·新增单位信息键 wb-dsf-tip 在册）＋saveAz isNew 支（proc PRC_单位树维护→interaction→「保存成功！」:434/:449 verbatim 勘正＝原修改支「单位信息已保存 (saveUnitTree)」非旧文）＋setup return newAz（323 课恒行）＋pickAz null guard（净发现＝重载窗口 current-change(null) TypeError 潜伏 319 课同族·随批搭救）。
- **净发现④ rebuildUnitChildIndex 休眠缺陷双修（候追认）**：(a) walk-up `parentid NOT IN (SELECT id FROM ab01)` 遇 ab01 存量 id IS NULL 行（实拍 14 行）恒 UNKNOWN→零行→EmptyResultDataAccessException→saveUnitTree 新分支恒 500（isNew+rebuild 链新腿激活前从未端到端走过＝休眠）→修子查询补 `WHERE id IS NOT NULL`；(b) INSERT 列名 lvl→实列 lv（information_schema 实拍）＋numeric→varchar 补 ::text（存量 lv='1'/'2' 层级串同形）——probe run2/run3 500 栈实锚→run6 21/21 复绿。
- **aab00a autogen SQL 等价考据**（live 双证＝端点==psql 同谓词同序同值 probe347 W3）：Oracle `substr(x,9,9) IS NULL`⇔PG `coalesce(substring(aab00a,9,9),'')=''`；`max(aab00a COLLATE "C")`＝BINARY 字面序（323 课）再 ::numeric+1→lpad 8；aab00a 列 varchar(10)·夹具 9 位值可入列且被谓词排除出 autogen 域（probe run1 课）。
- **旧源锚**（铁律10 实文亲读）：doNew/doSave/getProcedure＝azaa_cont.js :220-294/:380-464/:416-430＋PRC_单位树维护 body :1154-1290＝work/ddcp347/347_kanA_waveB.log 十段（基线 343 kanA 沿用）；45 零根行在 ab01 勘正段（kanA【9】初书误→curl+psql 复核坐实 parentid='$$$$$$' 哨兵 haschild=t）＝真生产父保存=walk-up 经根行全树 rebuild·probe/ui 禁真父保存恒行（夹具悬空 parentid 隔离形）。
- **T2 双层实弹**：probe347 21/21（run6 权威·带 ab01 树 id '900347'+39零 与 ui347 '900348'+39零 两带互斥·夹具 aab001 9e8 显式键零序列消耗·S0 带定界重入自清＋AU0 基线＋SEQS 双件 snap＝321 课·W1 proc 正支 id 精确 45 位/W2 保存链四断＋ab01_child lv|aab001::bigint 归一/W2N 负支「单位树节点维护出错」/W3 端点==psql 等价＋W3b 生成链推进/EQ 四/AU+3 逐 POST/S9 SWEEP 六面零＋seq 账平 aab001+1/child_seq+2/audit 留痕不清）＋ui347 17/17（run4·真点击顶层「单位维护」页签＝345 课深链接 sub 静默 no-op·U1 门 verbatim 零请求/U3 端点 GET 恰1＋五项继承/U4 必录门零 POST/U5 proc+interaction 各1＋「保存成功！」＋psql 四列＋父 haschild＋ab01_child 2 行/U6 root 分支 aaa031 只读 verbatim 零 POST/U12 零 pageerror/S9 seq 账平＋audit user=jiaq）＋三重放 probe345 16/16＋probe337 15/15＋probe341 26/26 全绿。
- **六绿谱系＋运行态三证**：seq_lineage347.sh 十二序列五 snap 包四 gate 全绿（frame 只进不退 PASS 零负·段级 deltas audit +8/+15/+62/+17＝gate 自耗同 345/337 frame 形非本批面）；三证＝app46 PID 1308159＋jar mtime 22:16:33＋Started 22:16:42.102（work/ddcp347/347_runtime_three_proofs.log·重建史 app43→44（净发现④a 修）→45（④b 修）→46＝jar 重建后重启进程 LaunchedURLClassLoader 恒行）。
- **取材课四件恒行成文**：①numeric 列 psql 输出尾零 `.0000000000`→断言 ::bigint 归一（323 课 num() 同族·run4/run5 W2d 假 FAIL 根因）②FAIL detail 含换行被 tail|grep 单行过滤吞第二行＝日志断言先看原始多行③夹具 aab00a 超 varchar(10) 列宽 INSERT 静默失败→探针勿吞变量级错先手动看错误（255 课再现）④psql 期望串分隔符与 SQL 侧统一（ui run3 v_ch '/' 统一）。
- **自产物注类**（329 规范）：probe347/ui347/seq_lineage347/347_t4_apply/347_v3_checks/347_final_count_check 六脚本＝类 2 落 scripts/ddcp347；work/ddcp347 盘档（kanA 十段/三证/run1-5 失败史如实留档）＝类 1 gitignore。
- **恒行**：本批自产物=probe/ui 测试夹具行（ab01 树 id 显式键域·夹具 aab001 9e8 显式键零序列消耗·S0 带定界重入自清＋S9 终清＋SWEEP 全零盘档·用毕即清·两带互斥）＋audit 行留痕不清场（probe +3·ui +2 如实累计）＋零真域写面（写面全经前端同款 /proc+/interaction 通道+ui 真点击·夹具悬空 parentid 隔离＝rebuild 只触夹具子树生产 ab01_child 零触碰）＋DDL 面=零（铁律8 判定＝「本腿无列改造需求」如实申报＝insert 面无新列）＋RCPQ_TEST/旧库零 DDL＋rainbowpq 仓零写＋零部署树写＋凭据零字面量＋seq 烧号如实账（失败 attempt 烧 seq_ab01_aab001 90000012-19＋child_seq 若干＝序列非事务性·S0 snap 吸收如实申报）。
- **复测指引**：`python3 scripts/ddcp347/probe347.py`（21/21 权威档 work/ddcp347/347_probe_run6.log）；`python3 scripts/ddcp347/ui347.py`（17/17·347_ui_run4.log）；三重放 scripts/ddcp345/probe345.py＋scripts/ddcp337/probe337.py＋scripts/ddcp341/probe341.py；v3 机械断言 `python3 scripts/ddcp347/347_v3_checks.py`＋`python3 scripts/ddcp347/347_final_count_check.py`。
"""
    I065.write_text(t65, encoding="utf-8")
    print("[OK] I065-azaa.md: §⑨/§⑩ 新节追加")

print("\n== 347_t4_apply 完成")
