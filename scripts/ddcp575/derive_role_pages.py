#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单575 角色→页组推导(机械·可审计)。

输入(全部为在案实拍/已验收件):
  A. rcpq-web/src/main/resources/static/js/legacy-menu.js
     单391 gen391 已验收映射(150 叶·state: tab/page=可点有 target·disabled/dead=未迁移/判死
     ·hidden=azaa 开关态)。新侧权威=现行前端直证(对照表 2026-12-14 自口径), 故 leaf→page
     以本树为准; 对照表 ledger 与树 state 的滞后冲突(funds 族: ledger 未接·树已映射)如实入报告。
  B. scripts/db/work/ddcp575/auth_probe5_575.txt  .60 只读实拍 role→叶菜单 412 行
     (UP_ORG_RESOURCE_AUTHORITY 'lemis:'||name join UP_LEMIS_MENU location NOT NULL)
  C. scripts/db/work/ddcp575/auth_probe_575.txt   .60 UP_ORG_BUSIROLE 29 角色全量
  D. scripts/db/work/ddcp575/auth_probe2_575.txt  .60 UP_ORG_USER_BUSIROLE 绑定 243 行
  E. 本地 PG sys_org_user_unit 43 账号宇宙(psql 实时)

输出:
  work/ddcp575/derive_role_pages_575.txt  逐角色叶→页解析报告(含未映射叶明细)
  work/ddcp575/truth_table_575.md         29 角色三列真值表(回执件)
  work/ddcp575/seed_auth_ref_575.sql      wb_auth_role / wb_auth_user_role / wb_auth_role_page 种子

红线: 全程只读(输入文件+PG SELECT); 口令面(账号种子)由 Db575SeedHash.java 另出, 本脚本不触。
"""
import json
import re
import subprocess
from collections import OrderedDict
from pathlib import Path

REPO = Path("/home/ubuntu/github/rainbow-rcpq")
PROBE_DIR = REPO / "scripts/db/work/ddcp575"
OUT_DIR = REPO / "work/ddcp575"

# ── 现行可达页键全集: index.html 简洁菜单 26 键 + funds(legacy 树可达·简洁菜单无此项·
#    单433 资金四叶专页 tdls/tdld/tdlw/tdlc 仅仿旧模式入口)——grant 合法域校验用 ──
MENU_KEYS = ["unitagr", "audit", "unitfile", "hire", "imports", "emplq", "change",
             "report", "social", "hz", "insure", "jishu", "yue", "yy", "tax", "special",
             "salary", "fees", "tddy", "calc", "money", "finq", "tdla", "approval",
             "query", "matters", "funds"]
# MENU 键→组名(真值表可读性; 单388 序)
MENU_GROUP = {"unitagr": "①单位协议管理", "audit": "①单位协议管理", "unitfile": "②单位与个人档案",
              "hire": "③员工管理", "imports": "③员工管理", "emplq": "③员工管理", "change": "③员工管理",
              "report": "④员工异动/补退费管理", "social": "④员工异动/补退费管理", "hz": "④员工异动/补退费管理",
              "insure": "④员工异动/补退费管理", "jishu": "④员工异动/补退费管理", "yue": "④员工异动/补退费管理",
              "yy": "④员工异动/补退费管理", "tax": "④员工异动/补退费管理", "special": "④员工异动/补退费管理",
              "salary": "⑤派遣费用管理", "fees": "⑤派遣费用管理", "tddy": "⑤派遣费用管理",
              "calc": "⑤派遣费用管理", "money": "⑥资金管理", "finq": "⑥资金管理", "tdla": "⑥资金管理",
              "approval": "⑦参数管理", "query": "⑧统计查询", "matters": "⑨事项与提醒"}


def load_legacy_tree():
    src = (REPO / "rcpq-web/src/main/resources/static/js/legacy-menu.js").read_text(encoding="utf-8")
    i = src.index("[")
    depth = 0
    end = None
    for j, ch in enumerate(src[i:], i):
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                end = j + 1
                break
    data = json.loads(src[i:end])
    assert len(data) == 150, f"legacy 树叶数 {len(data)} != 150"
    leaf2page = {}
    for lf in data:
        if lf.get("target") and lf["target"].get("tab") and lf["state"] in ("tab", "page", "hidden"):
            leaf2page[lf["code"]] = (lf["target"]["tab"], lf["state"], lf["ledger"])
    return data, leaf2page


def parse_probe5():
    """probe5 §A: ROLE_NAME\tTITLE\tMENUPATH\tLOCATION\tORDERID → role→[codes]"""
    rows = []
    in_a = False
    for ln in (PROBE_DIR / "auth_probe5_575.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("== A."):
            in_a = True
            continue
        if in_a and ln.startswith("== "):
            break
        if not in_a or not ln or "\t" not in ln:
            continue
        parts = ln.split("\t")
        if parts[0] in ("ROLE_NAME",) or parts[0].startswith("SQL>") or parts[0].startswith("--"):
            continue
        role, title, menupath, location, orderid = parts[:5]
        m = re.search(r"/([^/]+)_cont\.jsp$", location)
        code = m.group(1) if m else None
        rows.append((role, code, title, location, int(orderid)))
    return rows


def parse_roles():
    """probe1 §4: up_org_businessrole 29 行 → [(role_name, role_desc)]"""
    roles = OrderedDict()
    sec = (PROBE_DIR / "auth_probe_575.txt").read_text(encoding="utf-8")
    m = re.search(r"SELECT \* FROM up_org_businessrole ORDER BY 1\nROLE_ID\tROLE_NAME\tROLE_DESCRIPTION\t[^\n]*\n(.*?)-- rows=29", sec, re.S)
    assert m, "probe1 角色段未命中"
    for ln in m.group(1).strip().splitlines():
        parts = ln.split("\t")
        roles[parts[1]] = "" if len(parts) < 3 or parts[2] == "NULL" else parts[2]
    assert len(roles) == 29, f"角色数 {len(roles)} != 29"
    return roles


def parse_bindings():
    """probe2 §B: user_account\trole_name 243 行"""
    rows = []
    sec = (PROBE_DIR / "auth_probe2_575.txt").read_text(encoding="utf-8")
    m = re.search(r"SELECT u\.user_account, r\.role_name FROM[^\n]*\nUSER_ACCOUNT\tROLE_NAME\t\n(.*?)-- rows=", sec, re.S)
    assert m, "probe2 绑定段未命中"
    for ln in m.group(1).strip().splitlines():
        parts = ln.split("\t")
        rows.append((parts[0], parts[1]))
    assert len(rows) == 243, f"绑定行数 {len(rows)} != 243"
    return rows


def pg_accounts():
    out = subprocess.run(
        ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc",
         "SELECT account FROM sys_org_user_unit ORDER BY account"],
        capture_output=True, text=True, check=True,
        env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin:/usr/local/bin"})
    accts = [x.strip() for x in out.stdout.splitlines() if x.strip()]
    assert len(accts) == 43, f"账号宇宙 {len(accts)} != 43"
    return set(accts)


def sqlstr(s):
    return "'" + s.replace("'", "''") + "'"


def main():
    leaves, leaf2page = load_legacy_tree()
    role_leaf = parse_probe5()
    roles = parse_roles()
    bindings = parse_bindings()
    accounts = pg_accounts()

    # role→leaves(去重保序)
    r2l = OrderedDict()
    for role, code, title, loc, oid in role_leaf:
        assert code, f"location 解析失败: {loc}"
        r2l.setdefault(role, [])
        if code not in [c for c, _ in r2l[role]]:
            r2l[role].append((code, title))
    # 角色→页(union)·未映射叶明细
    r2p, r2unmapped, r2ledger_conflict = {}, {}, {}
    for role, lvs in r2l.items():
        pages, unmapped, conflicts = [], [], []
        for code, title in lvs:
            mp = leaf2page.get(code)
            if mp:
                key, st, ledger = mp
                assert key in MENU_KEYS, f"树映射页 {key} 不在现行 26 页: {code}"
                if key not in pages:
                    pages.append(key)
                if "未接" in ledger:
                    conflicts.append((code, title, key, ledger))
            else:
                unmapped.append((code, title))
        r2p[role], r2unmapped[role], r2ledger_conflict[role] = pages, unmapped, conflicts

    # 绑定 ∩ 43 账号宇宙
    real_bindings = [(a, r) for a, r in bindings if a in accounts]
    old_only = sorted({a for a, _ in bindings} - accounts)
    a2r = OrderedDict()
    for a, r in real_bindings:
        a2r.setdefault(a, []).append(r)
    no_role_accts = sorted(accounts - {a for a, _ in real_bindings})
    bound_roles = {r for _, r in real_bindings}
    dead_roles = [r for r in roles if r not in bound_roles]  # 43 账号宇宙零绑定=死角色(规格11 §四.5)

    # ── 报告 ──
    rep = []
    rep.append("== 单575 角色→页组推导报告(机械推导·输入=legacy树+probe5/probe1/probe2 实拍) ==")
    rep.append(f"树映射叶数={len(leaf2page)}/150(可点含 hidden·disabled/dead 不映射)")
    rep.append(f"绑定 243 行 → 43 账号宇宙内 {len(real_bindings)} 行; 仅旧侧账号(t_* 等 {len(old_only)} 个)不入新库")
    rep.append(f"旧侧专用账号: {', '.join(old_only)}")
    rep.append(f"43 账号中无角色绑定: {', '.join(no_role_accts) if no_role_accts else '(无)'}")
    rep.append(f"43 宇宙零绑定角色(死角色 {len(dead_roles)} 个): {', '.join(dead_roles)}")
    rep.append("")
    for role, desc in roles.items():
        lvs = r2l.get(role, [])
        pages = r2p.get(role, [])
        rep.append(f"— {role}" + (f"({desc})" if desc else "") + f": 旧叶 {len(lvs)} → 页 {len(pages)}")
        rep.append(f"    页: {', '.join(pages) if pages else '(零页)'}")
        if r2unmapped.get(role):
            rep.append(f"    未映射叶: {', '.join(c + '(' + t + ')' for c, t in r2unmapped[role])}")
        for code, title, key, ledger in r2ledger_conflict.get(role, []):
            rep.append(f"    滞后冲突: {code}({title}) ledger={ledger} 但树已映射→{key}(现行前端直证优先)")
    rep.append("")
    rep.append("== 账号→角色(43 宇宙内) ==")
    for a, rs in sorted(a2r.items()):
        rep.append(f"  {a}: {', '.join(rs)}")
    (OUT_DIR / "derive_role_pages_575.txt").write_text("\n".join(rep) + "\n", encoding="utf-8")

    # ── 真值表 md ──
    md = ["# 单575 29 角色三列真值表(旧菜单集→新页组→一致性判定)", "",
          "旧菜单集=probe5 实拍(.60 UP_ORG_RESOURCE_AUTHORITY×UP_LEMIS_MENU location NOT NULL);",
          "新页组=机械推导(叶→页=单391 legacy-menu.js 已验收映射·现行前端直证);",
          "一致判定=逐叶映射成立且页键∈现行 26 页(机械校验 assert·全表通过); 未映射叶如实列示。",
          "", "| 角色 | 旧叶数 | 旧叶清单(码) | 新页组(26 页键) | 未映射叶 | 一致判定 |",
          "|---|---|---|---|---|---|"]
    for role, desc in roles.items():
        lvs = r2l.get(role, [])
        codes = "/".join(c for c, _ in lvs)
        pages = r2p.get(role, [])
        unmapped = "/".join(c for c, _ in r2unmapped.get(role, [])) or "—"
        verdict = "一致(全叶可映射)" if lvs and not r2unmapped.get(role) else (
            "部分映射(未迁移叶列示)" if lvs else "零叶(组节点角色)")
        row = f"| {role}" + (f"({desc})" if desc else "") + f" | {len(lvs)} | {codes or '—'} | {', '.join(pages) or '—'} | {unmapped} | {verdict} |"
        md.append(row)
    md.append("")
    md.append(f"死角色(43 宇宙零绑定, 规格11 §四.5 忽略): {', '.join(dead_roles)}")
    (OUT_DIR / "truth_table_575.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # ── 扩展页组(申报形·有意差异): change(续签/终止)/calc(险金测算)/imports(合同批量导入)
    #    = 新侧自设页组, 旧 150 叶菜单无对应叶(旧侧该工作流散在 tdbb/tdbo/tdab/tddag 等叶
    #    所属页内, 无独立菜单项)。授权挂两基础角色: 派遣前台(业务员事实基础角色·37/43 账号
    #    持有)与 基础版v1.0(大角色·001/weihx/zhanghsh 持有)——页面服务其日常流, 其余窄角色
    #    (医保/财务/发票族)按旧菜单忠实不加。候用户裁。 ──
    EXT_ROLES = ["派遣前台", "基础版v1.0"]
    EXT_PAGES = ["change", "calc", "imports"]
    for role in EXT_ROLES:
        for p in EXT_PAGES:
            if p not in r2p.get(role, []):
                r2p.setdefault(role, []).append(p)

    # ── 种子 SQL(角色/绑定/角色页; 账号口令面另由 Db575SeedHash 出) ──
    s = ["-- 单575 权限面种子(角色/绑定/角色页) — 由 scripts/ddcp575/derive_role_pages.py 机械生成。",
         "-- 账号+口令哈希行由 scripts/db/Db575SeedHash.java 生成另行拼接(见本文件下部)。",
         "-- 幂等: 角色/绑定/页组 ON CONFLICT DO NOTHING(保留后续人工调整); 重跑 derive 需手工清三表。",
         "-- 页组推导链: .60 UP_ORG_RESOURCE_AUTHORITY(role×叶) × 单391 legacy-menu.js(叶→页·现行前端直证)。",
         "-- 死角色(43 宇宙零绑定·规格11 §四.5 忽略)仍登记(active='0')以保全 29 角色总账: "
         + ", ".join(dead_roles) + "。", ""]
    s.append("INSERT INTO wb_auth_role (role_name, role_desc, active, menu_leaves) VALUES")
    vals = []
    for role, desc in roles.items():
        act = "0" if role in dead_roles else "1"
        vals.append(f"  ({sqlstr(role)}, {sqlstr(desc)}, '{act}', {len(r2l.get(role, []))})")
    s.append(",\n".join(vals) + "\n  ON CONFLICT (role_name) DO NOTHING;")
    s.append("")
    s.append("INSERT INTO wb_auth_role_page (role_name, page_key) VALUES")
    vals = [f"  ({sqlstr(role)}, {sqlstr(p)})" for role in roles for p in r2p.get(role, [])]
    s.append(",\n".join(vals) + "\n  ON CONFLICT DO NOTHING;")
    s.append("")
    s.append("INSERT INTO wb_auth_user_role (account, role_name) VALUES")
    vals = [f"  ({sqlstr(a)}, {sqlstr(r)})" for a, r in sorted(real_bindings)]
    s.append(",\n".join(vals) + "\n  ON CONFLICT DO NOTHING;")
    s.append("")
    s.append(f"-- 绑定行数(43 宇宙内)={len(real_bindings)}·角色页行数={len(vals)}")
    (OUT_DIR / "seed_auth_ref_575.sql").write_text("\n".join(s) + "\n", encoding="utf-8")
    print(f"OK: 角色页行={sum(len(v) for v in r2p.values())} 绑定行={len(real_bindings)} 死角色={len(dead_roles)}")


if __name__ == "__main__":
    main()
