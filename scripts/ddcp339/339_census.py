# -*- coding: utf-8 -*-
"""339 批 T1 普查生成器(单 339 验收 2: TB90 直连查询面清单落盘档逐面注记+勘A 实录落档)。
产物:
  work/ddcp339/339_census_faces.log  — 24 store 普查总表(新侧调用点双形制扫描)+逐面分类处置
  work/ddcp339/339_kanA_ghost_src.log — 旧源实文亲读实录(管理族旧查询面+旧物理删 DELETE+新侧锚)
可重跑: 施加后再跑=断言 bae_void 过滤在位(验收 2 复核闸)。
"""
import pathlib, re, sys, datetime

ROOT = pathlib.Path(".")
PAGES = ROOT / "rcpq-web/src/main/resources/static/js/pages"
META = ROOT / "rcpq-service/src/main/resources/xa-metadata.json"
OUT = ROOT / "work/ddcp339"
OUT.mkdir(parents=True, exist_ok=True)

STORES = ["tb90Store", "tb90Store_1", "tb90Store_grid", "tb90Store_tmp", "tb90Store_query",
          "tb90Store_detail", "tb90Store_xq", "tb90Store_zz",
          "tb91Store", "tb91Store_grid", "tb91Store_query", "tb91Store_xqsh",
          "tb92Store", "tb92Store_detail",
          "v_ab01_tb90Store", "v_ab01_tb90Store_1",
          "v_ab01_tb90_tb93Store", "v_ab01_tb90_tb93Store_L", "v_ab01_tb90_tb93Store_Q",
          "v_dw_tb90Store", "v_dw_tb90Store_1",
          "v_tc90_tb90_tb93Store", "v_tc90_tb91Store_L", "v_tc90_tb91Store_Q"]

# 逐面分类处置表(考据=2026-12-10 全仓双形制扫描+旧源对照·铁律10 旧源出处随 kanA 实录):
#   FIX = 列表/条件校验查询面→补过滤(本批 5 面); ECHO = 主键直取回显面→维持可达逐面注记(裁定权指导方);
#   VIEW = 视图承载列表面→本批双约束(DDL 零+勿动 SELECT 列清单)无合规机制→挂账候裁;
#   NAT = 状态前置过滤天然不含 void 行→注记不改; DONE337 = 337 已过滤; W = 写面非查询面;
#   DEAD = 无新侧调用点(旧 face 未接/零入口)→ghost 不可达注记; DRILL = 计算路径消费面(另一 ghost 类)→挂账候裁
CLASS = {
    "tb90Store": [
        ("approval.js loadTdaa(暂存协议列表·:306)", "FIX", "补过滤 bae_void:0(本批施加)·状态域 r=1+t=1 天然不含 void 行=双重保险"),
        ("approval.js loadTdac(协议管理列表·:744)", "FIX", "补过滤 bae_void:0(本批施加)·无预置过滤=probe337 D1 实锚面"),
        ("approval.js tdacQueryDlg(高级查询弹窗·:784)", "FIX", "补过滤 bae_void:0(本批施加)·void 行 r=2 本可穿过三 fx"),
        ("audit.js d3CheckAtb904(协议类别唯一性校验·:777)", "FIX", "补过滤 bae_void:0(本批施加)·条件校验查询面=列表语义·旧 :219-233 HQL 物理删=查不到(不滤则「提交审核」假冲突)"),
        ("audit.js DLG3 bgcl 回显链(:669·atb900 直取)", "ECHO", "主键直取回显面=维持可达勿径改(单 339 边界④·裁定权指导方)·bgcl 流 tb90 本不 void(r 恢复 3)·UI 链上遊列表已滤=正常流不可达 void 行"),
    ],
    "tb90Store_query": [
        ("approval.js tdacQueryDlg 同面 store 侧(:784)", "FIX", "见 tb90Store 第 3 条(同面异 store)·metadata 增列本批施加"),
    ],
    "tb90Store_detail": [
        ("approval.js openDet(tdab 详情回显·:512·atb900 直取)", "ECHO", "主键直取回显面=维持可达勿径改(边界④)·上遊 tdab 网格走 v_ab01_tb90Store_1 状态预滤=NAT·正常流不可达 void 行; 旧侧行为=物理删后同键取行=空行(如带陈旧键深链=形变申报: 新回行/旧空行·不可达面如实记)"),
    ],
    "tb90Store_xq": [
        ("approval.js tdab_dialog_xq 回显(:402·atb900 直取)", "ECHO", "主键直取回显面=维持可达勿径改(边界④)"),
        ("audit.js DLG3 xqcl 回显链(:661·atb91z 直取)", "ECHO", "同上·xqcl 取消后 tb91 审核单亦 void→tdae 网格(load3 已滤)不见该行=正常流不可达"),
    ],
    "tb90Store_zz": [
        ("audit.js DLG3 zzcl 回显链(:675·atb91z 直取)", "ECHO", "主键直取回显面=维持可达勿径改(边界④)·zzcl 流 tb90 不 void(八字段 null+恢复)"),
    ],
    "tb90Store_1": [], "tb90Store_grid": [], "tb90Store_tmp": [],
    "tb91Store": [
        ("audit.js saveDlg3 再次提交写腿(:862·interaction S 通道)", "W", "写面非查询面=零触碰(单 339 边界①·TdaeCancelCases 唯一写入口恒行维持)"),
    ],
    "tb91Store_grid": [
        ("audit.js load2 tdad 协议信息审核列表(:546)", "FIX", "补过滤 bae_void:0(本批施加)·tb91 审批列表族 ghost(单 339 T1③ anticipate)·列 337 已增"),
        ("audit.js load3 tdae 处理台列表(:636)", "DONE337", "337 已滤(bae_void:0 固定参+列 337 增)·probe337 EQ 系断言在册"),
    ],
    "tb91Store_query": [], "tb91Store_xqsh": [],
    "tb92Store": [
        ("audit.js DLG3 bgcl 回显链(:668·atb920 直取)", "ECHO", "主键直取回显面=维持可达勿径改(边界④)·bgcl 取消后 tb92 行 void+tb91 亦 void→tdae 网格不见=正常流不可达; 旧物理删后同键取行=空·带陈旧键深链=形变申报(不可达面)"),
    ],
    "tb92Store_detail": [],
    "v_ab01_tb90Store": [
        ("audit.js DLG3 bgcl 回显链(:670·aab001)", "ECHO", "回显面=维持可达勿径改(边界④)·视图未滤(DDL 零)·上遊 tb90Store 链正常流不可达 void 行"),
    ],
    "v_ab01_tb90Store_1": [
        ("approval.js loadTdab(待审协议列表·:384)", "NAT", "状态预滤 atb90p=1+atb90r=3: void 行 r∈{2,1}(qxcl r=2 不动/xqcl 续签稿 r=1)恒≠3=天然不含 void 行(TdaeCancelCases 唯一写入口不变式·probe339 不变式腿钉)·注记不改"),
        ("approval.js azaaSave 有效协议附加门(:225)", "NAT", "同上(atb90r=3 预滤)·且视图未滤=DDL 零边界下无改点·不变式腿钉"),
    ],
    "v_ab01_tb90_tb93Store": [
        ("query.js NB_DLGS.tb93 月结算钻取窗(:618)", "DRILL", "计算路径消费面(另一 ghost 类·同 tj016 计数腿族)→挂账候裁勿径改·逐腿裁定权指导方"),
        ("salary.js swLoadForm tddd 计算回显(:342·atb930 直取)", "ECHO", "主键直取回显面=维持可达勿径改(边界④)·上遊列表已滤(若挂账裁决后)=正常流不可达"),
        ("query.js tdbb 详情回显(:1177·atb930 直取)", "ECHO", "同上(维持可达勿径改)"),
    ],
    "v_ab01_tb90_tb93Store_L": [
        ("query.js tdda 工资项目细项设置列表(:64)", "VIEW", "视图承载列表面: 视图 SELECT 不含 bae_void→调用点参数=validCols 静默丢(333 净发现②); 视图加列=动 SELECT 列清单(禁)+视图 WHERE=DDL(单 339 边界 DDL 零)→双约束下无合规机制=挂账候裁(候选 SQL 随回执不执行)"),
        ("query.js tddc 导入工资信息维护列表(:72)", "VIEW", "同上"),
        ("salary.js tddb 单位工资列表(:683)", "VIEW", "同上"),
        ("salary.js tddbExpCsv 导出通道(:879)", "VIEW", "同上(同网格查询面导出)"),
    ],
    "v_ab01_tb90_tb93Store_Q": [
        ("salary.js tddb 单元反查(:730·atb900 直取)", "ECHO", "主键直取回显面=维持可达勿径改(边界④)·上遊 tddb 列表行点击带入=正常流不可达 void 行"),
    ],
    "v_dw_tb90Store": [], "v_dw_tb90Store_1": [],
    "v_tc90_tb90_tb93Store": [
        ("query.js tdic 退休申报列表(:131)", "VIEW", "视图承载列表面(单消费者·视图 WHERE 本系干净修法)→同 VIEW 双约束=挂账候裁(候选 SQL 随回执·337 v_tc90_tb91 三支先例形)"),
    ],
    "v_tc90_tb91Store_L": [
        ("audit.js load tdbd 员工信息审核列表(:203)", "DONE337", "337 v_tc90_tb91 三支 WHERE tb91.bae_void=0 已滤(SELECT 列清单零改动·行集 no-op 97964 恒)·probe337 VW 腿在册"),
    ],
    "v_tc90_tb91Store_Q": [],
}
# 计算路径(非 iquery 直连·server 端): ghost 类②挂账
DRILL_SERVER = [
    ("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION(tj016) tb90/tb91 计数腿", "DRILL", "TdStatCases.kt 计数 SQL 读 tb90/tb91 无 bae_void 概念→void 行膨胀计数 vs 旧物理删=另一 ghost 类→挂账候裁勿径改(逐腿裁定权指导方)"),
    ("/wb/tdna-drill tb90/tb91 kind 钻取(WorkbenchController 自写 SQL)", "DRILL", "同上(333 批交付面·消费窗直读基表)"),
]

def scan_call_sites():
    """双形制扫描: store:"X" 对象参 + ["REQ...","X",{ 位置链(audit.js DLG3)"""
    sites = {s: [] for s in STORES}
    for f in sorted(PAGES.glob("*.js")):
        txt = f.read_text(encoding="utf-8")
        for ln, line in enumerate(txt.splitlines(), 1):
            s = line.strip()
            if s.startswith("//"): continue
            for st in STORES:
                if f'store: "{st}"' in line:
                    sites[st].append(f"{f.name}:{ln}")
                elif f'"{st}", {{' in line and 'REQ-' in line:
                    sites[st].append(f"{f.name}:{ln}(链)")
    return sites

def main():
    meta = __import__("json").loads(META.read_text(encoding="utf-8"))
    stores = meta.get("stores", meta)
    sites = scan_call_sites()
    L = []
    L.append(f"== 339 TB90 族直连面普查总表 (生成 {datetime.datetime.now():%F %T})")
    L.append("普查域=rcpq-web static/js/pages/*.js 双形制(store:\"X\" 对象参+audit.js DLG3 位置链)+xa-metadata 24 store")
    L.append("分类: FIX=本批补过滤(5 面)·ECHO=主键直取回显面维持可达勿径改(边界④·裁定权指导方)")
    L.append("      VIEW=视图承载列表面(DDL 零+勿动 SELECT 列清单双约束→挂账候裁)·NAT=状态预滤天然不含 void 行")
    L.append("      DONE337=337 已滤·W=写面非查询面零触碰·DEAD=无新侧调用点·DRILL=计算路径消费面(另一 ghost 类挂账)")
    L.append("")
    nfix = ndead = 0
    for st in STORES:
        sdef = stores.get(st, {})
        has_bv = any(c.get("name") == "bae_void" for c in sdef.get("columns", []))
        cs = sites[st]
        L.append(f"── {st}  table={sdef.get('table')}  metadata.bae_void={'有' if has_bv else '无'}  调用点={len(cs)}")
        if not cs:
            L.append("   [DEAD] 无新侧调用点(旧 face 未接/零入口)=新 UI ghost 不可达·注记不改")
            ndead += 1
        for tag, cls, why in CLASS.get(st, []):
            L.append(f"   [{cls}] {tag} :: {why}")
            if cls == "FIX": nfix += 1
    L.append("")
    L.append("── 非直连计算路径(server 端消费面·ghost 类②)")
    for tag, cls, why in DRILL_SERVER:
        L.append(f"   [{cls}] {tag} :: {why}")
    L.append("")
    L.append(f"== 普查小计: FIX 补过滤面={nfix}·DEAD 零入口 store={ndead}/24·ECHO 维持可达=逐面注记在册·VIEW/DRILL 挂账候裁在册")
    # ── 施加后复核闸: 5 个 FIX 调用点 bae_void: "0" 在位 ──
    L.append("")
    L.append("== 施加复核闸(重跑=复核):")
    expect = [("approval.js", "loadTdaa", 'bae_void: "0", page: String(st.tdaa.page)'),
              ("approval.js", "loadTdac", 'bae_void: "0", page: String(st.tdac.page)'),
              ("approval.js", "tdacQueryDlg", 'store: "tb90Store_query", bae_void: "0"'),
              ("audit.js", "load2 tdad", 'atb911__in: "11,12,13,14", bae_void: "0"'),
              ("audit.js", "d3CheckAtb904", 'atb90r__nin: "5", bae_void: "0"')]
    allok = True
    for fname, tag, needle in expect:
        txt = (PAGES / fname).read_text(encoding="utf-8")
        ok = txt.count(needle) == 1
        L.append(f"[{'PASS' if ok else 'FAIL'}] {fname} {tag} bae_void 过滤在位")
        allok &= ok
    mok = all(any(c.get("name") == "bae_void" for c in stores[s]["columns"])
              for s in ["tb90Store", "tb90Store_query", "tb91Store_grid"])
    L.append(f"[{'PASS' if mok else 'FAIL'}] xa-metadata tb90Store/tb90Store_query/tb91Store_grid bae_void 列在位")
    allok &= mok
    L.append(f"== 339_census {'ALL PASS' if allok else 'FAIL'}")
    (OUT / "339_census_faces.log").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[-(len(expect) + 3):]))
    return 0 if allok else 1

def kanA():
    """旧源实文亲读实录(铁律10: 引旧行为必附旧源实文出处 file:line)"""
    OLD = pathlib.Path("/home/ubuntu/github/rainbowpq/src/main/webapp/lemis/pages/td/a")
    L = [f"== 339 kanA 旧源实文亲读实录 (采集 {datetime.datetime.now():%F %T}·只读)",
         "基准=旧物理删行不可见(单 339 边界③·修复基准无需业务拍板); 旧取消路径 DELETE 锚=work/ddcp337/337_kanA_p5_src.log(337 批亲读在册)", ""]
    def cut(rel, a, b, note):
        p = OLD / rel
        L.append(f"── {rel} :{a}-:{b} {note}")
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        for i in range(a - 1, min(b, len(lines))):
            L.append(f"{i+1}\t{lines[i]}")
        L.append("")
    cut("c/tdac_cont.js", 11, 20, "协议管理 page_init(主网格 tb90Store 族·qs_1 绑定)")
    cut("c/tdac_cont.js", 87, 96, "tdac 行点击 v_ab01_tb90Store/tb90Store_tmp 链(atb900 直取回显旧形=ECHO 面旧源)")
    cut("a/tdaa_cont.js", 60, 70, "暂存协议 picker→tb90Store atb900 直取(旧面无主网格=299 形态改铸注记基)·:140 atb90r='2' 提交审核旧写")
    cut("d/tdad_cont.js", 66, 72, "tdad doQuery=tb91Store_grid 域 atb911 in(11,12,13,14)——旧物理删期已取消审核单不在库=域内行恒活行")
    cut("e/tdae_dialog_qxcl.js", 218, 234, "doCheckAtb904 唯一性校验 HQL 实文: select atb90r from TB90 where atb90r!='5' and atb904=… and aab001=…(无 bae_void 概念=物理删期已取消协议查不到不可能假拦)")
    cut("e/tdae_dialog_qxcl.js", 346, 364, "qxcl doCancel 旧物理删实文(337 亲读重录·tb90/tb91 双 DELETE)")
    # 新侧锚
    L.append("── 新侧锚(rainbow-rcpq·本批施加后)")
    new_a = (ROOT / "rcpq-web/src/main/resources/static/js/pages/approval.js").read_text(encoding="utf-8").splitlines()
    new_d = (ROOT / "rcpq-web/src/main/resources/static/js/pages/audit.js").read_text(encoding="utf-8").splitlines()
    def show(lines, tag, lo, hi):
        L.append(f"   {tag}")
        for i in range(lo - 1, hi):
            if i < len(lines): L.append(f"   {i+1}\t{lines[i]}")
    for idx, line in enumerate(new_a, 1):
        if 'bae_void: "0"' in line: L.append(f"   approval.js:{idx}\t{line.strip()}")
    for idx, line in enumerate(new_d, 1):
        if 'bae_void: "0"' in line: L.append(f"   audit.js:{idx}\t{line.strip()}")
    L.append("   TdaeCancelCases.kt :32-33/:43-44/:52-56 UPDATE … SET bae_void='1'(337 唯一写入口)")
    L.append("")
    L.append("== 对照结论(逐 FIX 面): 旧=已取消行物理不存在→一切查询面不可见; 新=bae_void='1' 逻辑在库→本批五面补过滤后查询面不可见=与旧等价(机制差异=337 列改造有意差异之随动面·338 裁①采信)")
    (OUT / "339_kanA_ghost_src.log").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"kanA 实录: {len(L)} 行 → 339_kanA_ghost_src.log")

if __name__ == "__main__":
    rc = main()
    kanA()
    sys.exit(rc)
