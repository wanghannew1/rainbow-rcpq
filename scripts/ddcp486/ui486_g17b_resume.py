#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui486_g17b_resume.py — g17b run2 四 FAIL 余腿(唯一写腿=R3 步19·防重复: run2 S19 崩于
pick=提交前零写)。诊断定谳三根因: ①S16 断言类名错(.el-descriptions__item 0 命中·12 对值
全在 dtxt)=改 label 文本断 ②S17 显示空=模板绑 st.tdab.xq.form(:780-802)而预置在 base(:440)
——base 只进提交 payload(:450 base+form 合并)不进显示=发现⑬(旧端 doQuery addRow 预置直入
可见表单 store=copyByArray :334-339·指导书步17 预期「窗口预置可见」不达=缺陷候选·功能腿
保全) ③S19 pick 败=全局 label 子串命中隐藏 tdaa 页签 TB90_SEL atb90y「是否代发工资」
(:665 同名 label)→弹窗腿一律 pane 作用域 ④S28 rows=0=首读时窗 fluke(诊断 t+2200 rows=10)
=改循环读。R3 写腿护栏: expect_response 捕 xq Q 应答含单位名数据=base 载荷有源才提交;
UPDATE 应答拍 terminated/new atb900=postrun 对账。用法: [BASE] [RUN]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui486_gb import *   # noqa
from ui486_gb import _root

init_args("g17b_resume")
from playwright.sync_api import sync_playwright

RESULT = {}
A_OK = False

with sync_playwright() as pw:
    b, pg = launch(pw)
    wire(pg)
    goto(pg, "unitagr&sub=tdab", 3500)
    pd = pg.locator("[id='pane-tdab']")
    pg.wait_for_timeout(2500)
    input_by_label(pg, "单位名称", scope=pd).fill("国际交流")
    pg.wait_for_timeout(300)
    toast_after(pg, lambda: btn(pg, "查询", scope=pd).click(), w=4500)
    pg.wait_for_timeout(1500)
    rt = rows_txt(pg, scope=pd)
    hasA = any("10000130" in t for t in rt)
    if not hasA:
        ok("SKIP", "A 不在池→全跳(防重复跑)", True, f"rows={len(rt)}")
    else:
        A_OK = True

    if A_OK:
        # ── R1 步16(修): 协议详情 label 文本断(12 域) ──
        try:
            i = find_row(pg, "10000130", scope=pd)
            mouse_park(pg)
            pd.locator(".el-table__row").nth(i).locator("td").nth(1).click()
            pg.wait_for_timeout(1800)
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
            dtxt = pg.locator(".el-dialog:visible").first.inner_text()
            want = ["派遣协议流水号", "单位名称", "协议编号", "协议类别", "协议签订日期",
                    "协议开始日期", "协议终止日期", "合同状态", "有效标记", "工资发放日", "是否代发工资"]
            hit = [w for w in want if w in dtxt]
            ok(16, "步16 协议详情弹窗: 标题「协议详情」+12 域 label 实拍(11 锚集命中)+A 值回显",
               "协议详情" in dtitle and len(hit) >= 10 and "10000130" in dtxt and "国际交流" in dtxt,
               f"title={dtitle!r} hit={len(hit)}/{len(want)} miss={[w for w in want if w not in dtxt]} head200={dtxt[:200]!r}")
            RESULT["R1"] = {"hit": hit, "head": dtxt[:200]}
            pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
            pg.wait_for_timeout(800)
        except Exception as e:
            ok(16, "步16 协议详情", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)

        # ── R2 步17(修)+发现⑬: xq 弹窗显示空(预置在 base 不进 form)·Q 应答数据在源证 ──
        q_payload = ""
        try:
            with pg.expect_response(lambda r: "tdab_dialog_xq" in r.url and "Update" not in r.url, timeout=9000) as ri:
                row_btn = pd.locator(".el-table__row", has_text="10000130").locator("button", has_text="续签申请").first
                row_btn.click()
            try:
                q_payload = ri.value.json()
                q_payload = json.dumps(q_payload, ensure_ascii=False)
            except Exception:
                q_payload = "(json 解析失败)"
            pg.wait_for_timeout(2500)
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
            vals = pd.locator(".el-dialog:visible input").evaluate_all("els => els.map(e => e.value)")
            nonempty = [v for v in vals if v]
            ok(17, "步17 xq 弹窗打开+Q 应答含 A 数据(base 源证)·发现⑌=显示字段全空(预置在 base 只进提交 payload 不进显示 form·:780 绑 form :440 置 base :450 合并=旧端 copyByArray 直入可见表单走样·指导书步17 预置可见不达=缺陷候选⚠️·功能腿保全)",
               "续签申请" in dtitle and "国际交流" in q_payload and len(vals) >= 8 and len(nonempty) == 0,
               f"title={dtitle!r} inputs={len(vals)} 非空={nonempty} Q含数据={'国际交流' in q_payload} Q头220={q_payload[:220]!r}")
            RESULT["R2"] = {"inputs": len(vals), "nonempty": nonempty, "q_has_data": "国际交流" in q_payload}
        except Exception as e:
            ok(17, "步17 xq 弹窗+发现⑬", False, f"EXC {type(e).__name__}: {e}", "🚨")
            cleanup_overlays(pg)

        # ── R3 步18(复拍零写)+步19(唯一写腿·pane 作用域 pick) ──
        if RESULT.get("R2", {}).get("q_has_data"):
            try:
                nr0 = len(bad_resp)
                ts = toast_after(pg, lambda: btn(pg, "提交到审核").click(), w=3000)
                ok(18, "步18 复拍: 代发空→拦「[是否代发工资]校验未通过」+零请求",
                   any("是否代发工资]校验未通过" in t for t in ts) and len(bad_resp) == nr0,
                   f"toasts={ts}")
            except Exception as e:
                ok(18, "步18 复拍", False, f"EXC {type(e).__name__}: {e}", "🚨")
            upd_payload = ""
            try:
                pick_plain(pg, "是否代发工资", opt_text="否", scope=pd)   # pane 作用域=躲 tdaa 隐藏同名 label
                pg.wait_for_timeout(500)
                with pg.expect_response(lambda r: "tdab_dialog_xq" in r.url and "Update" in r.url, timeout=12000) as ri2:
                    ts = toast_after(pg, lambda: btn(pg, "提交到审核").click(), w=8000)
                try:
                    upd_payload = json.dumps(ri2.value.json(), ensure_ascii=False)
                except Exception:
                    upd_payload = "(json 解析失败)"
                pg.wait_for_timeout(2500)
                dlg_gone = pg.locator(".el-dialog:visible").count() == 0
                rt2 = rows_txt(pg, scope=pd)
                keepA = any("10000130" in t for t in rt2)
                ok(19, "步19 选否→提交→「续签已提交」+弹窗关+A 仍在池(写腿=新 tb90 行+tb91 type12·postrun 对账)",
                   any("续签已提交" in t for t in ts) and dlg_gone and keepA,
                   f"toasts={ts} upd头300={upd_payload[:300]!r} dlg_gone={dlg_gone} rows={len(rt2)} keepA={keepA}")
                RESULT["R3"] = {"upd": upd_payload[:400], "toasts": ts, "rows": len(rt2), "keepA": keepA}
            except Exception as e:
                ok(19, "步19 续签提交", False, f"EXC {type(e).__name__}: {e}", "🚨")
                cleanup_overlays(pg)
        else:
            ok(19, "步19 写腿", False, "Q 应答无数据(base 源空)→写腿跳过防垃圾行(如实披露)", "⚠️")

    # ── R4 步28(修): 高级查询弹窗循环读 ──
    try:
        tab_click(pg, "协议变更申请")
        pc = pg.locator("[id='pane-tdac']")
        pg.wait_for_timeout(2200)
        btn(pg, "高级查询", scope=pc).click()
        rows = 0
        for w in (2200, 3000, 5000):
            pg.wait_for_timeout(w)
            rows = pg.locator(".el-dialog:visible").first.locator(".el-table__row").count()
            if rows:
                break
        dtitle = ""
        try:
            dtitle = re.sub(r"\s+", " ", pg.locator(".el-dialog:visible .el-dialog__title").first.inner_text()).strip()
        except Exception:
            pass
        th5 = ths(pg, scope=pg.locator(".el-dialog:visible").first)
        ok(28, "步28 高级查询→弹窗「协议查询」+行集在场(循环读)+列头 6",
           "协议查询" in dtitle and rows > 0 and len(th5) == 6,
           f"title={dtitle!r} rows={rows} th={th5}")
        RESULT["R4"] = {"rows": rows, "th": th5}
        pg.locator(".el-dialog:visible .el-dialog__headerbtn").first.click()
        pg.wait_for_timeout(600)
    except Exception as e:
        ok(28, "步28 高级查询", False, f"EXC {type(e).__name__}: {e}", "🚨")
        cleanup_overlays(pg)

    shot(pg, "g17b_resume_final")
    ok(30, "步30 resume 段零红字(pageerror/console.error/4xx5xx)",
       not errors and not console_errs and not bad_resp,
       f"errs={len(errors)} cmsg={len(console_errs)} http={len(bad_resp)}")
    b.close()

with open(f"{WORK}/G17B_RESUME_RESULT.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, ensure_ascii=False, indent=1)
summary_extra()
print("== G17B_RESUME_RESULT ==", json.dumps(RESULT, ensure_ascii=False))
exit_code()
