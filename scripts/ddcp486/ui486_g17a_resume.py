#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g17a_resume.py — g17a run4 余腿续跑(防重复造行·不全量重跑):
A(10000130 代理)/B(10000131 政府雇员) 选行→提交到审核(run4 直提撞存前 dup 自击假阳性=发现③
·选行 pickTdaa 回填 atb900→fx 排自身=工作路径实证); C(10000132) run4 已删(fresh 网格不现=
DB 删实证腿); D(10000133 其他) 暂存保留零触碰。
已知形变预告(代码注 :293-295 自承): fresh 会话 commit 腿 tb91.atb910=null(网格行无 atb910 列)
→服务端 persist 第二条日志=双日志形变·postrun SQL 如实拍。
用法: [BASE] [RUN]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g17a_resume")
from playwright.sync_api import sync_playwright

RESULT = {}


def rp(pg):
    return _root(pg)


def find_cat(pg, root, zh):
    rt = rows_txt(pg, scope=root)
    return next((i for i, t in enumerate(rt)
                 if "国际交流服务中心" in t and zh in t), -1)


def commit_via_row(pg, root, zh, step):
    i = find_cat(pg, root, zh)
    if i < 0:
        ok(step, f"{zh} 行不在网格", False, "i=-1", "🚨")
        return False
    row_click(pg, i, root); pg.wait_for_timeout(700)
    toast_after(pg, lambda: btn(pg, "提交到审核", root).click(), w=2500)
    mt, ts = mbox_act(pg, "确定", w=5000)
    pg.wait_for_timeout(2500)
    gone = find_cat(pg, root, zh) < 0
    conf = "是否确定《提交到审核》" in mt
    hit = any("已提交到审核" in t for t in ts)
    ok(step, f"{zh} 选行→提交→confirm「是否确定《提交到审核》?」+toast+行离暂存网格(r=2)",
       conf and hit and gone, f"confirm={mt!r} toasts={ts} gone={gone}")
    return bool(conf and hit and gone)


with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)

    goto(pg, "unitagr", 3500)
    root = rp(pg)
    try:
        iA = find_cat(pg, root, "代理"); iB = find_cat(pg, root, "政府雇员")
        iD = find_cat(pg, root, "其他"); iC = find_cat(pg, root, "外包")
        ok(1, "复跑前置: A/B/D 在网格+C 已离(fresh load 无僵尸=DB 删实证)",
           iA >= 0 and iB >= 0 and iD >= 0 and iC < 0,
           f"A={iA} B={iB} D={iD} C={iC}(run4 步11 已删)")
        RESULT["pre"] = {"A": iA, "B": iB, "C": iC, "D": iD}
    except Exception as e:
        ok(1, "复跑前置", False, f"EXC {type(e).__name__}: {e}", "🚨")
    try:
        RESULT["A"] = commit_via_row(pg, root, "代理", 2)
    except Exception as e:
        ok(2, "A 提交", False, f"EXC {type(e).__name__}: {e}", "🚨")
    try:
        RESULT["B"] = commit_via_row(pg, root, "政府雇员", 3)
    except Exception as e:
        ok(3, "B 提交", False, f"EXC {type(e).__name__}: {e}", "🚨")
    try:
        rt = rows_txt(pg, scope=root)
        drow = next((t for t in rt if "国际交流服务中心" in t and "其他" in t), "")
        ok(4, "终态: D 暂存行留网格+全程零红字",
           "其他" in drow and not errors and not console_errs and not bad_resp,
           f"D行={drow[:50]!r} errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)}")
    except Exception as e:
        ok(4, "终态", False, f"EXC {type(e).__name__}: {e}", "🚨")
    b.close()

with open(f"{WORK}/G17A_RESUME_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== RESUME_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
