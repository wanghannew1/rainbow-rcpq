#!/bin/bash
# anchor_scan_448.sh — 单445 批2 交付前行号引证 sed 逐条自核（447 勘微② 恒行 (a)(b)(c) 应用）
# 引证=（文件版本×行号）双元组：跨 commit 引证以 git show 实拍；双 dump 族双版同拍示异文。
# 用法: anchor_scan_448.sh | tee work/ddcp445/anchorscan_448.log
set -u
PQ=/home/ubuntu/github/rainbowpq/work
RC=/home/ubuntu/github/rainbow-rcpq
KT=$RC/rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td

hr() { echo "──────── $* ────────"; }

hr "旧源 A: pkg_all/PACKAGE_BODY_PKG_保险人员增减.sql ($(wc -l < $PQ/pkg_all/PACKAGE_BODY_PKG_保险人员增减.sql) 行)"
echo "[M64/A2 三门] :7084/:7102/:7120:"; sed -n '7084p;7102p;7120p' "$PQ/pkg_all/PACKAGE_BODY_PKG_保险人员增减.sql"
echo "[M64/A1 四门] :7350/:7372/:7399/:7435:"; sed -n '7350p;7372p;7399p;7435p' "$PQ/pkg_all/PACKAGE_BODY_PKG_保险人员增减.sql"

hr "异文对照: work/pkg_保险人员增减.sql ($(wc -l < $PQ/pkg_保险人员增减.sql) 行·同行号异文=全路径限定必要性实证)"
sed -n '7084p;7102p;7120p;7350p' "$PQ/pkg_保险人员增减.sql"

hr "旧源 B: pkg_all/PACKAGE_BODY_PKG_保险补退.sql :2940 (M70 门)"
sed -n '2940p' "$PQ/pkg_all/PACKAGE_BODY_PKG_保险补退.sql"
echo "[异文对照] work/pkg_保险补退.sql ($(wc -l < $PQ/pkg_保险补退.sql) 行) :2940:"
sed -n '2940p' "$PQ/pkg_保险补退.sql"

hr "旧源 C: PACKAGE_BODY_PKG_费用结算.sql (M67/A5 :1286·A6 :1353·M49 站点3 :2341-2349)"
sed -n '1286p;1353p' "$PQ/pkg_all/PACKAGE_BODY_PKG_费用结算.sql"
sed -n '2341,2349p' "$PQ/pkg_all/PACKAGE_BODY_PKG_费用结算.sql"

hr "旧源 D: PACKAGE_BODY_PKG_RCPQ_FZ_新结算.sql (M31 两腿 :716/:754·M49 站点1 :735-740)"
sed -n '716p;754p' "$PQ/pkg_all/PACKAGE_BODY_PKG_RCPQ_FZ_新结算.sql"
sed -n '735,740p' "$PQ/pkg_all/PACKAGE_BODY_PKG_RCPQ_FZ_新结算.sql"

hr "新仓 Jishu6Cases.kt: A1 四门 :103/:112/:122/:139·col40 :270·A2 门 :277"
sed -n '103p;112p;122p;139p;270p;277p' "$KT/Jishu6Cases.kt"

hr "新仓 TdSupplement.kt: M70 门 :54"
sed -n '54p' "$KT/TdSupplement.kt"

hr "新仓 TdFzJsCases.kt: 游标 :123-125·M31 块 :329-333·SQL 腿 :342·aae013 :345·绑定 :352"
sed -n '123,125p;329,333p;342p;345p;352p' "$KT/TdFzJsCases.kt"

hr "新仓 TdSettleCalc.kt: A5 :236·A6 :266-267·M49 注释锚 :289-291·SQL :321·绑定 :355"
sed -n '236p;266,267p;289,291p;321p;355p' "$KT/TdSettleCalc.kt"

hr "新仓 TdbpImportCases.kt: 回锚注释 :143-145·字面量 :928/:1151"
sed -n '143,145p;928p;1151p' "$KT/TdbpImportCases.kt"
echo "[跨版本双元组] HEAD(e7fcf5d) 字面量行:"; git -C "$RC" show HEAD:rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdbpImportCases.kt | sed -n '927p;1150p'
echo "[跨版本双元组] 244b839(H02 修复前) 字面量行:"; git -C "$RC" show 244b839:rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdbpImportCases.kt | sed -n '906p;1129p'

hr "新仓 TdSupplementSb.kt: sheBao 入口水位 :21·离职门 :212-214·TJ0A2 块头 :225·atj0a1 :238"
sed -n '21p;212,214p;225p;238p' "$KT/TdSupplementSb.kt"

hr "新仓 TdSupplementBc.kt: fun :13·入口水位 :16·'16' 块 bba200 :44"
sed -n '13p;16p;44p' "$KT/TdSupplementBc.kt"

hr "锚扫完毕 $(date '+%F %T')"
