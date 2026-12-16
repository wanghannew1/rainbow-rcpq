#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gen391.py — 单391/393 仿旧模式菜单数据生成器: rainbowpq 指导方标准答案 verbatim 转制为
rcpq-web/src/main/resources/static/js/legacy-menu.js。

产源沿革: v1=legacy_menu_map_391.json(单391·组序取叶首现序·ORDERID 并列字典序破列=首组错位缺陷);
v2=legacy_menu_map_391_v2.json(单393 指导方产出·叶增 gseq 组序键·组序=gseq asc·台账不变 150/62/60/25/2/1)。
恒行: 本文件为唯一产源, 产物勿手改(改=回生成器·同 388 split388 课); 自证数字一律落 PROOF
日志(实测数字落档恒行·389 txtlen 勘微收编)。
跑法: python3 scripts/ddcp_menu/gen391.py(单433 子波3 起入库 scripts/·439 恒行=引用套件
齐挪 scripts/·原 work/ddcp_menu/ 路径作废)
"""
import json, os

SRC = "/home/ubuntu/github/rainbowpq/work/ddcp388_dir/legacy_menu_map_391_v2.json"  # 单393: v1→v2(组序=gseq asc·ORDERID 并列按物理行序破列·指导方产出)
OUT = "rcpq-web/src/main/resources/static/js/legacy-menu.js"
PROOF = "work/ddcp_menu/gen391_v2_proof.log"  # 单393 验收③: 组序三证机械自证落档(数字落盘恒行)

m = json.load(open(SRC, encoding="utf-8"))
leaves = m["leaves"]
assert len(leaves) == 150, f"叶数 {len(leaves)} != 150"
assert all("gseq" in x for x in leaves), "v2 契约: 每叶须带 gseq(组序键)"
# ── 单409 子波1 F: tdcan 叶 sub=null→"yy"(408 定谳改形·挂接 report yy 参保异议查询页签)。
# 改形申报: map 产源在 rainbowpq(执行方禁写)——override 在生成器侧=持久源, 再生成不回退;
# target 其余字段不动(408 定谳改形=只加 sub 一行)。 ──
SUB_OVR = {("tdcan",): "yy"}
_ovr_n = 0
for lf in leaves:
    if (lf.get("code"),) in SUB_OVR and lf.get("target"):
        lf["target"]["sub"] = SUB_OVR[(lf.get("code"),)]
        _ovr_n += 1
assert _ovr_n == len(SUB_OVR), f"SUB_OVR 未全部命中: 命中 {_ovr_n}/{len(SUB_OVR)}"

# ── 单433 子波1: A 级 5 叶复活 override(state disabled→tab+target+badge 清+remark 清·tdic
# 先例形=最小复活面)。map 产源在 rainbowpq 禁写——override 在生成器侧=持久源, 再生成不回退
# (409 F 同律)。五叶: azbc→unitfile/azbc·tdha→query/tdha·tdhbb→query/tdhbb·tdhee→query/tdhee
# ·tdir→matters/tdir(宿主归属=各 gseq 组邻叶先例: gseq3 个人基本信息→unitfile·gseq9 统计查询
# →query·gseq10 事项管理→matters)。 ──
REVIVE_OVR = {
    "azbc":  {"tab": "unitfile", "sub": "azbc"},
    "tdha":  {"tab": "query",    "sub": "tdha"},
    "tdhbb": {"tab": "query",    "sub": "tdhbb"},
    "tdhee": {"tab": "query",    "sub": "tdhee"},
    "tdir":  {"tab": "matters",  "sub": "tdir"},
    # 单433 子波2: 资金四叶(tdls 到账个人 I140/tdld 到账个人转账确认 I150/tdlw 单位欠费核销
    # I141/tdlc 工资可发确认 I149)→funds 专页四签(sub=叶 code 同名=三证①菜单叶 code↔页签 sub
    # 同名可溯)。宿主=新专页一页四签(finq 一页多叶 lx/lv 先例+tdla 资金组专页先例·money=工作台
    # 化非签式页/finq=查询族不承载写面故新立)。
    "tdls":  {"tab": "funds", "sub": "tdls"},
    "tdld":  {"tab": "funds", "sub": "tdld"},
    "tdlw":  {"tab": "funds", "sub": "tdlw"},
    "tdlc":  {"tab": "funds", "sub": "tdlc"},
    # 单433 子波3: 垫付两叶(tdlt 垫付申请 I145/tdlz 垫付审核 I146·资金组 seq7/8)→funds 专页
    # 六签(sub=叶 code 同名同律)。宿主=funds 既有专页扩签(子波2 四叶同页)。
    "tdlt":  {"tab": "funds", "sub": "tdlt"},
    "tdlz":  {"tab": "funds", "sub": "tdlz"},
}
_rv_n = 0
for lf in leaves:
    o = REVIVE_OVR.get(lf.get("code"))
    if o and lf.get("state") == "disabled":
        lf["state"] = "tab"
        lf["target"] = {"tab": o["tab"], "sub": o["sub"]}
        lf["badge"] = ""
        lf["remark"] = ""
        _rv_n += 1
assert _rv_n == len(REVIVE_OVR), f"REVIVE_OVR 未全部命中: 命中 {_rv_n}/{len(REVIVE_OVR)}"

# ── 单413 AZAA_OVR(单433 补立): azaa 复活态(badge/remark+tip azaaOn 感知分支)413 系手工直改
# legacy-menu.js(生成器外)·单433 REVIVE_OVR 再生冲掉=本地电池 ui391 C3/E2+ui413_azaa A2/A3
# 实锚——补立生成器侧持久 override(map 产源禁写·REVIVE_OVR 同律): badge/remark 回 413 形,
# state hidden+target unitfile/azaa map 已合勿动; tip 模板 azaaOn 分支同步回 413 形(下方 js 模板)。──
AZAA_OVR = {"badge": "已复活可点", "remark": "已复活可点(单413·2026-12-16 用户直令·azaaOn=true)"}
_az_n = 0
for lf in leaves:
    if lf.get("code") == "azaa" and lf.get("state") == "hidden":
        lf["badge"] = AZAA_OVR["badge"]
        lf["remark"] = AZAA_OVR["remark"]
        _az_n += 1
assert _az_n == 1, f"AZAA_OVR 未命中: {_az_n}"
from collections import Counter
st = Counter(x["state"] for x in leaves)
# 单433 子波2: tab 67→71·disabled 20→16(资金四叶复活·REVIVE_OVR 上方±4)
# 单433 子波3: tab 71→73·disabled 16→14(垫付两叶复活·同上方±2)
assert st == {"tab": 73, "page": 60, "disabled": 14, "dead": 2, "hidden": 1}, f"state 账不符: {st}"

# ── 单393 组序自证: 组块连续(叶不交错)+各根内 gseq 单调不减+三证(首组/首叶/综合子组序) ──
blocks = []  # [ [root, group, gseq, 叶数] ]
for x in leaves:
    g = (x["root"], x["group"])
    if not blocks or (blocks[-1][0], blocks[-1][1]) != g:
        assert all((b[0], b[1]) != g for b in blocks), f"组叶交错(非连续块): {g}"
        blocks.append([g[0], g[1], x["gseq"], 1])
    else:
        blocks[-1][3] += 1
from itertools import groupby
for root, grp in groupby(blocks, key=lambda b: b[0]):
    seqs = [b[2] for b in grp]
    assert seqs == sorted(seqs), f"{root} 组序 gseq 非升序: {seqs}"
first_group = (blocks[0][0], blocks[0][1])
first_leaf = leaves[0]["title"]
zh_groups = [(b[1], b[2]) for b in blocks if b[0] == "综合信息管理"]
assert first_group == ("人才派遣管理", "单位协议管理"), f"人才派遣首组={first_group}"
assert first_leaf == "新签单位协议申请", f"组首叶={first_leaf}"
assert [z[0] for z in zh_groups] == ["系统参数信息管理", "在线问题管理平台"], f"综合子组序={zh_groups}"

body = json.dumps(leaves, ensure_ascii=False, indent=2)
# 嵌进 JS: 逐叶对象换行缩进已由 indent=2 给出, 再统一抬 2 空格
body = "\n".join(("  " + ln) if ln else ln for ln in body.splitlines())

js = f"""/* 仿旧模式菜单数据(单391·单393 组序 v2): 旧系统左侧树 150 叶逐项深链映射——机读标准答案 verbatim 转制。
   产源=rainbowpq work/ddcp388_dir/legacy_menu_map_391_v2.json(指导方 f9 产出·自检账+单409 SUB_OVR
   +单433 REVIVE_OVR(子波1 五+子波2 四+子波3 二=十一叶复活·生成器侧持久源)+单413 AZAA_OVR
   生成器侧持久 override: 可点 133=tab 73+page 60·置灰 17=disabled 14+dead 2+hidden 1
   ·置灰 28→17 账=单433 十一叶复活递减(子波1五+子波2四+子波3二);
   组序=gseq asc·ORDERID 并列物理行序破列(人才派遣首组=单位协议管理·综合子组=系统参数→在线问题);
   人读版=rainbowpq docs/新旧菜单对照表-2026-12-14.md)。本文件由 scripts/ddcp_menu/gen391.py
   生成, 勿手改; 渲染/切换逻辑在 index.html(挂载点级·逐行申报), 本文件仅数据+纯函数。 */
(() => {{
  const LEAVES = {body};

  /* 旧树形: 双根呈现序=map 根序, 组序=叶首次出现序(v2 叶序已按组序键 gseq 排妥) */
  function tree() {{
    const roots = [];
    const ri = new Map(), gi = new Map();
    for (const lf of LEAVES) {{
      if (!ri.has(lf.root)) {{ ri.set(lf.root, roots.length); roots.push({{ root: lf.root, groups: [] }}); }}
      const r = roots[ri.get(lf.root)];
      const gk = lf.root + "|" + lf.group;
      if (!gi.has(gk)) {{ gi.set(gk, r.groups.length); r.groups.push({{ group: lf.group, leaves: [] }}); }}
      r.groups[gi.get(gk)].leaves.push(lf);
    }}
    return roots;
  }}

  /* azaa 联动: unitfile.js 挂 WB.azaaState=st.az(reactive 引用·1 行镜像), 简洁模式
     页签复活(azaaOn=true)时仿旧菜单「单位维护」叶同步可点(模板经 computed 追踪)。 */
  function azaaOn() {{ return WB.azaaState ? !!WB.azaaState.azaaOn : false; }}

  /* 置灰说明文案(map badge/remark 的人读面) */
  function tip(lf) {{
    if (lf.state === "disabled") return "该功能尚未迁移到新系统";
    if (lf.state === "dead") return "旧系统已停用功能";
    if (lf.state === "hidden") return WB.azaaState && WB.azaaState.azaaOn ? "已复活可点(单413·2026-12-16)" : "维护页签已隐藏(简洁模式复活 azaaOn 后此处同步可点)";
    return "";
  }}

  WB.legacyMenu = {{ LEAVES, tree, azaaOn, tip }};
}})();
"""
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(js)

# 机械自证落档(单393 验收③·数字落盘恒行)
import datetime
lines = [
    "单393 机械自证落档(gen391.py)",
    f"时点: {datetime.datetime.now().isoformat(timespec='seconds')}",
    f"产源: {SRC}",
    f"产物: {OUT}",
    f"账1 叶数: {len(leaves)}",
    f"账2 state 账: {dict(st)} (可点 {st['tab'] + st['page']}=tab {st['tab']}+page {st['page']}"
    f"·置灰 {st['disabled'] + st['dead'] + st['hidden']})",
    f"账3 组块: {len(blocks)} 组 / 双根={sorted({b[0] for b in blocks})}",
    "账4 组序(叶首现序·各根内 gseq 单调不减已验·组块连续已验):",
]
for i, b in enumerate(blocks, 1):
    lines.append(f"  {i:2d}. {b[0]}|{b[1]}  gseq={b[2]}  叶数={b[3]}")
lines += [
    f"三证① 人才派遣首组={first_group[0]}|{first_group[1]} (gseq={blocks[0][2]})",
    f"三证② 组首叶={first_leaf} (map[0] code={leaves[0].get('code')} seq={leaves[0].get('seq')})",
    f"三证③ 综合信息管理子组序={[z[0] for z in zh_groups]} (gseq={[z[1] for z in zh_groups]})",
    f"产物行数: {len(js.splitlines())}",
    "结论: 生成前机械断言全过(v2 组序契约成立·产物=verbatim 转制)",
]
open(PROOF, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"legacy-menu.js 生成: {len(leaves)} 叶 state={dict(st)} 行数={len(js.splitlines())} 自证→{PROOF}")
