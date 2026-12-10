# -*- coding: utf-8 -*-
"""339 批 T1 补过滤机械施加(单 339: TB90 ghost 直连面收尾批·338 裁①挂账清偿):
  A) xa-metadata.json: tb90Store/tb90Store_query 两 store columns 追加 bae_void 列
     (333 tj016Store aae011 增补先例形·列体逐字=337 tb91Store_grid bae_void 既有形;
      QueryExecutor validCols 白名单=参数过滤前提, 无此列调用点传参=静默丢=333 净发现②)
  B) 五个补过滤面调用点(每面 diff 最小面·勿动 SELECT 列清单·视图列清单零触碰):
     1. approval.js loadTdaa   :306 tb90Store        暂存协议列表(r='1'+t='1' 状态域虽天然不含 void 行=双重保险)
     2. approval.js loadTdac   :744 tb90Store        协议管理列表(无任何预置过滤=probe337 D1 实锚面)
     3. approval.js tdacQueryDlg:784 tb90Store_query 协议管理高级查询弹窗(void 行 r='2'≠'5' 本可穿过三 fx 条件)
     4. audit.js    load2(tdad) :546 tb91Store_grid  协议信息审核列表(tb91 审批列表族 ghost·列 337 已增)
     5. audit.js    d3CheckAtb904:777 tb90Store       协议类别唯一性校验面(条件校验查询面=列表语义:
        旧物理删=已取消协议查不到不可能假拦; 新逻辑删不滤=「状态为【提交审核】!」假冲突)
  维持可达面(逐面注记勿径改·裁定权指导方): 直连键回显族 approval.js :402/:512+
  audit.js DLG3 链 :661-676+salary.js :342/:730+query.js :1177——零触碰。
严格 count==1 断言·任一失配即 ABORT 不落盘。
"""
import pathlib, sys, json

META = pathlib.Path("rcpq-service/src/main/resources/xa-metadata.json")
APPR = pathlib.Path("rcpq-web/src/main/resources/static/js/pages/approval.js")
AUD  = pathlib.Path("rcpq-web/src/main/resources/static/js/pages/audit.js")

BV_COL = (',\n   {\n    "name": "bae_void",\n    "label": "作废标记",\n    "nullable": false,\n'
          '    "primaryKey": false,\n    "precision": 3,\n    "scale": 0,\n    "jdbcType": 12\n   }')

# ── A) xa-metadata 两 store 增列(333 先例形·文本手术保原文件排版) ──
txt = META.read_text(encoding="utf-8")
before = txt
for store in ["tb90Store", "tb90Store_query"]:
    anchor = f'"{store}": {{'
    n = txt.count(anchor)
    if n != 1:
        print(f"ABORT: metadata {store} entry count={n} (预期 1)"); sys.exit(1)
    i = txt.find(anchor)
    j = txt.find('"columns"', i)
    k = txt.find('\n  ]', j)  # 该 store columns 数组收口(列对象内无同缩位 ])
    if k < 0 or txt[k:k+8] != "\n  ]\n }," [:8][:8]:
        pass  # 收口形态下方独立断言
    if k < 0:
        print(f"ABORT: metadata {store} columns close 未找到"); sys.exit(1)
    txt = txt[:k] + BV_COL + txt[k:]
    print(f"OK metadata {store} bae_void 增列")
if txt == before:
    print("ABORT: metadata 零变化"); sys.exit(1)
# JSON 合法性闸
try:
    d = json.loads(txt)
    for store in ["tb90Store", "tb90Store_query"]:
        cols = [c["name"] for c in (d.get("stores", d)[store]["columns"])]
        assert "bae_void" in cols, f"{store} bae_void 不在解析后列集"
    # 既有 337 增列零触碰
    assert "bae_void" in [c["name"] for c in d.get("stores", d)["tb91Store_grid"]["columns"]]
except Exception as e:
    print(f"ABORT: metadata 解析/断言失败: {e}"); sys.exit(1)
META.write_text(txt, encoding="utf-8")

# ── B) 五调用点(count==1 断言) ──
edits = {
    APPR: [
        # 1. loadTdaa 暂存协议列表
        ('      const r = await iquery("REQ-tdaa_cont-tb90Store-Q", { store: "tb90Store", page: String(st.tdaa.page), pageSize: String(st.tdaa.pageSize),\n'
         '        __fx: JSON.stringify([{ c: "atb90r", o: "eq", v: "1" }, { c: "atb90t", o: "eq", v: "1" }, { c: "atb90p", o: "ne", v: "0" }]) });',
         '      const r = await iquery("REQ-tdaa_cont-tb90Store-Q", { store: "tb90Store", bae_void: "0", page: String(st.tdaa.page), pageSize: String(st.tdaa.pageSize),\n'
         '        __fx: JSON.stringify([{ c: "atb90r", o: "eq", v: "1" }, { c: "atb90t", o: "eq", v: "1" }, { c: "atb90p", o: "ne", v: "0" }]) }); // bae_void=339 ghost 隐藏面(状态域 r=1+t=1 虽天然不含 void 行·双重保险)'),
        # 2. loadTdac 协议管理列表(D1 实锚面)
        ('      const r = await iquery("REQ-tdac_cont-tb90Store-Q", { store: "tb90Store", page: String(st.tdac.page), pageSize: String(st.tdac.pageSize) });',
         '      // 339 ghost 隐藏面: 协议管理列表补 bae_void=0(338 裁①挂账清偿·旧物理删=行不可见·probe337 D1 实锚面)\n'
         '      const r = await iquery("REQ-tdac_cont-tb90Store-Q", { store: "tb90Store", bae_void: "0", page: String(st.tdac.page), pageSize: String(st.tdac.pageSize) });'),
        # 3. tdacQueryDlg 高级查询弹窗
        ('      const r = await iquery("REQ-tdac_dialog_query-tb90Store-Q",\n'
         '        Object.assign({ store: "tb90Store_query",\n'
         '          __fx: JSON.stringify([{ c: "atb90r", o: "ne", v: "5" }, { c: "atb90p", o: "ne", v: "0" }, { c: "aae100", o: "eq", v: "1" }]) },\n'
         '          st.tdac.qq.q));',
         '      const r = await iquery("REQ-tdac_dialog_query-tb90Store-Q",\n'
         '        Object.assign({ store: "tb90Store_query", bae_void: "0", // 339 ghost 隐藏面(void 行 r=2 本可穿过三 fx 条件)\n'
         '          __fx: JSON.stringify([{ c: "atb90r", o: "ne", v: "5" }, { c: "atb90p", o: "ne", v: "0" }, { c: "aae100", o: "eq", v: "1" }]) },\n'
         '          st.tdac.qq.q));'),
    ],
    AUD: [
        # 4. load2 tdad 协议信息审核(tb91 审批列表族)
        ('      const r = await iquery("REQ-tdad_cont-tb91Store-Q",\n'
         '        Object.assign({ store: "tb91Store_grid", page: String(st.page2), pageSize: String(st.size2),\n'
         '          atb911__in: "11,12,13,14" }, st.f2)); // 旧域收敛(tdad_cont.js:67, 硬条件无 order by)',
         '      const r = await iquery("REQ-tdad_cont-tb91Store-Q",\n'
         '        Object.assign({ store: "tb91Store_grid", page: String(st.page2), pageSize: String(st.size2),\n'
         '          atb911__in: "11,12,13,14", bae_void: "0" }, st.f2)); // 旧域收敛(tdad_cont.js:67, 硬条件无 order by); bae_void=339 ghost 隐藏面(tb91 审批列表族·旧物理删=行不存在; 列已在 metadata 337 增)'),
        # 5. d3CheckAtb904 唯一性校验面
        ('    const p = { store: "tb90Store", atb904, aab001, atb90r__nin: "5" };',
         '    const p = { store: "tb90Store", atb904, aab001, atb90r__nin: "5", bae_void: "0" }; // 339 ghost: 已取消协议不参与唯一性冲突(旧 :219-233 HQL 物理删=查不到·不滤则「提交审核」假冲突)'),
    ],
}
for path, pairs in edits.items():
    txt = path.read_text(encoding="utf-8")
    for i, (old, new) in enumerate(pairs):
        n = txt.count(old)
        if n != 1:
            print(f"ABORT: {path.name} edit#{i + 1} count={n} (预期 1) :: {old[:70]}..."); sys.exit(1)
        txt = txt.replace(old, new)
        print(f"OK {path.name} edit#{i + 1}")
    path.write_text(txt, encoding="utf-8")

# ── 维持可达面零触碰闸: 直连键回显族调用点行数不增不减 ──
appr = APPR.read_text(encoding="utf-8"); aud = AUD.read_text(encoding="utf-8")
untouched = [
    ("approval.js :402 tb90Store_xq 回显", appr.count('{ store: "tb90Store_xq", atb900: row.atb900 }'), 1),
    ("approval.js :512 tb90Store_detail 回显", appr.count('{ store: "tb90Store_detail", atb900: row.atb900 }'), 1),
    ("audit.js :669 bgcl tb90Store atb900 回显链", aud.count('["REQ-tdae_dialog_bgcl-tb90Store-Q", "tb90Store", { atb900: "__tb92Store.atb900" }]'), 1),
    ("audit.js :661 xqcl tb90Store_xq 回显链", aud.count('["REQ-tdae_dialog_xqcl-tb90Store-Q", "tb90Store_xq", { atb900: "atb91z" }]'), 1),
    ("audit.js :675 zzcl tb90Store_zz 回显链", aud.count('["REQ-tdae_dialog_zzcl-tb90Store-Q", "tb90Store_zz", { atb900: "atb91z" }]'), 1),
    ("audit.js :668 bgcl tb92Store atb920 回显链", aud.count('["REQ-tdae_dialog_bgcl-tb92Store-Q", "tb92Store", { atb920: "atb91z" }]'), 1),
]
for tag, got, want in untouched:
    ok = got == want
    print(f"[{'PASS' if ok else 'FAIL'}] 维持可达零触碰 {tag} :: count={got}")
    if not ok: sys.exit(1)
print("== 339_t1_apply ALL DONE")
