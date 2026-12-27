#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe539_ui.py — 单539 任务③ 运行态抽验（报数单零刀·纯只读 UI 拍）。

N 腿(新侧·双端 local/.70): 11 页 button 全量盘点(report 页 8 内页签逐拍)+R1-R9 断言——
  A 类票=宿主面键名零活按钮; S1/S2=disabled 占位在役拍; 乙一波闭账键 LIVE 旁证(K3 勘误证据)。
O 腿(8091 老侧·--old8091): 登录后 21 页 button 全量盘点(id/label/visible)+O1-O19 断言——
  票面锚 runtime 在证(A 类旧侧有键)+S1-S5 自隐 display:none 复验(8091 完整树)。
零写面: 全程只 goto+读 DOM·不点击提交类控件·零夹具零库动。
浏览器族: 禁 ulimit(448 自伤课)。
用法: python3 -u scripts/ddcp539/probe539_ui.py http://localhost:18080 run_local
      python3 -u scripts/ddcp539/probe539_ui.py http://172.16.0.70:18080 run_70
      python3 -u scripts/ddcp539/probe539_ui.py http://localhost:8091/rcpq run_8091 --old8091
输出: work/ddcp539/probe539_ui_<RUN>.log + probe539_ui_<RUN>.json (+shots/*.png)
"""
import json, os, sys, time
from datetime import datetime
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
OLD = "--old8091" in sys.argv
WORK = "/home/ubuntu/github/rainbow-rcpq/work/ddcp539"
os.makedirs(f"{WORK}/shots", exist_ok=True)
LOG = f"{WORK}/probe539_ui_{RUN}.log"
JSN = f"{WORK}/probe539_ui_{RUN}.json"

print(f"# BASE={BASE} run={RUN} mode={'old8091' if OLD else 'new-side'} RUN_TS={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
out = open(LOG, "w", encoding="utf-8")
def w(s=""):
    print(s); out.write(s + "\n")

NP, NF = 0, 0
def ok(step, name, cond, extra=""):
    global NP, NF
    tag = "PASS" if cond else "FAIL"
    NP, NF = (NP + 1, NF) if cond else (NP, NF + 1)
    w(f"{step} {tag} {name}" + (f" | {extra}" if extra else ""))

def absent(btns, names, ctx):
    """names 中每个文本在 btns(t 文本全等集合)中零命中→True"""
    texts = {b["t"] for b in btns if b["v"]}
    miss = [n for n in names if n in texts]
    return (not miss), f"缺证={miss if miss else '全零命中✓'} 活按钮数={len([b for b in btns if b['v']])}"

# 新侧按钮采集(el-button 渲染为原生 button)
JS_NEW = """() => JSON.stringify(Array.from(document.querySelectorAll('button')).map(b => ({
  t: (b.innerText || '').trim(), d: !!(b.disabled || b.classList.contains('el-button--disabled')),
  v: !!(b.offsetParent || b.getClientRects().length) })))"""
# 老侧按钮采集(unieap dojo Button=div[dojoType][label] + 原生 button/input)
JS_OLD = """() => JSON.stringify(Array.from(document.querySelectorAll('[dojoType*="Button"],button,input[type=button],input[type=submit]')).map(b => ({
  id: b.id || '', lbl: b.getAttribute('label') || '', t: ((b.innerText || b.value || '') + '').trim().slice(0, 30),
  vis: !!(b.offsetParent || b.getClientRects().length) })))"""
JS_TOOLBAR = """() => !!document.querySelector('toolbar[export], [export]')"""
# 老侧 widget 采集(dojo 解析后原 div 被替换·jsid 存活于 widgetid 属性=主采集)
JS_WID = """() => JSON.stringify(Array.from(document.querySelectorAll('[widgetid]')).map(b => ({
  id: b.getAttribute('widgetid') || '', vis: !!(b.offsetParent || b.getClientRects().length),
  lbl: b.getAttribute('label') || '' })))"""

data = {"run": RUN, "base": BASE, "old": OLD, "ts": datetime.now().isoformat(timespec="seconds")}

with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:120]))

    if OLD:
        # ── 登录(357 形) ──
        pg.goto(f"{BASE}/", wait_until="networkidle", timeout=30000)
        if pg.locator("#j_username").count():
            pg.locator("#j_username").fill(os.environ.get("OLD_USER", "zhanghsh"))
            pg.locator("#j_password").fill(os.environ.get("OLD_PASS", "888888"))
            pg.locator("#j_password").press("Enter")
            pg.wait_for_load_state("networkidle", timeout=30000)
        ok("L", "login", pg.locator("#j_username:visible").count() == 0, f"url={pg.url[-50:]}")

        PAGES = [
            ("tdca", "/pages/td/c/a/tdca_cont.jsp"),
            ("tdcae", "/pages/td/c/ae/tdcae_cont.jsp"),
            ("tdcae_dialog_knbj", "/pages/td/c/ae/tdcae_dialog_knbj.jsp"),
            ("tdhm", "/pages/td/h/m/tdhm_cont.jsp"),
            ("tdhy", "/pages/td/h/y/tdhy_cont.jsp"),
            ("tdcax", "/pages/td/c/ax/tdcax_cont.jsp"),
            ("tdcbe", "/pages/td/c/be/tdcbe_cont.jsp"),
            ("tdcag", "/pages/td/c/ag/tdcag_cont.jsp"),
            ("tdcbo", "/pages/td/c/bo/tdcbo_cont.jsp"),
            ("tdcbn", "/pages/td/c/bn/tdcbn_cont.jsp"),
            ("tdcd", "/pages/td/c/d/tdcd_cont.jsp"),
            ("tdcc", "/pages/td/c/c/tdcc_cont.jsp"),
            ("tdcq", "/pages/td/c/q/tdcq_cont.jsp"),
            ("tdcl", "/pages/td/c/l/tdcl_cont.jsp"),
            ("tdcas", "/pages/td/c/as/tdcas_cont.jsp"),
            ("tdix", "/pages/td/i/x/tdix_cont.jsp"),
            ("tdbo", "/pages/td/b/o/tdbo_cont.jsp"),
            ("tdbr", "/pages/td/b/r/tdbr_cont.jsp"),
            ("tdcaz", "/pages/td/c/az/tdcaz_cont.jsp"),
            ("tdaa", "/pages/td/a/a/tdaa_cont.jsp"),
        ]
        inv = {}
        for name, path in PAGES:
            try:
                pg.goto(f"{BASE}{path}", wait_until="networkidle", timeout=25000)
                pg.wait_for_timeout(1200)
                # 全 frame 扫(486 恒行: Unieap cont 页多为 frameset·顶层文档无按键 id 键)
                # 双采集: widgetid 表(id+vis 主证·dojo 解析后 jsid 存活处)+button 文本表
                btns, wids, tbars = [], [], []
                for fr in pg.frames:
                    try:
                        tail = fr.url.split("/")[-1][:34]
                        bs = json.loads(fr.evaluate(JS_OLD))
                        for b in bs:
                            b["frame"] = tail
                        btns.extend(bs)
                        ws = json.loads(fr.evaluate(JS_WID))
                        for x in ws:
                            x["frame"] = tail
                        wids.extend(ws)
                        if fr.evaluate(JS_TOOLBAR):
                            tbars.append(tail)
                    except Exception:
                        pass  # about:blank 等非页 frame 静默跳过
                inv[name] = {"btns": btns, "wids": wids, "toolbar_export": bool(tbars), "tbars": tbars}
                vis = sum(1 for b in wids if b["vis"])
                w(f"-- old/{name}: widgets={len(wids)}(可见{vis}) btn文本={len(btns)} frames={len(pg.frames)} toolbar_export={bool(tbars)}{tbars}")
            except Exception as e:
                inv[name] = {"error": str(e)[:150]}
                w(f"-- old/{name}: 采集异常 {type(e).__name__}: {str(e)[:100]}(如实申报)")
        data["old_inventory"] = inv

        def ids(name): return ({b["id"] for b in inv.get(name, {}).get("wids", [])}
                               | {b["id"] for b in inv.get(name, {}).get("btns", [])})  # 原生 button 无 widgetid·并集(tdhm/tdhy 形)
        def lbls(name):
            s = {b["lbl"] or b["t"] for b in inv.get(name, {}).get("btns", [])}
            s |= {b["lbl"] for b in inv.get(name, {}).get("wids", []) if b["lbl"]}
            return s
        def vis_of(name, bid):
            for b in inv.get(name, {}).get("wids", []):
                if b["id"] == bid: return b["vis"]
            return None

        # O1 tdca 7 键(#1-#7 票面 runtime)
        want = {"jsid_export", "jsid_export1", "jsid_export2", "jsid_export3", "jsid_do", "jsid_undo", "jsid_knbj"}
        got = want & ids("tdca")
        ok("O1", "tdca 7键在DOM", len(got) == 7, f"{len(got)}/7 缺={sorted(want - got)}")
        # O2 tdcae 11 键(#8-#13+C8-C12)+C8-C11 可见性证据行(③新知: C8/C9 自隐·C10/C11 旧活)
        want = {"jsid_export3", "jsid_export4", "jsid_print1", "jsid_knbj", "jsid_query_tab4", "jsid_export6",
                "jsid_modify", "jsid_import", "jsid_commit", "btn_gycx", "jsid_commit1"}
        got = want & ids("tdcae")
        ok("O2", "tdcae 11键在DOM", len(got) == 11, f"{len(got)}/11 缺={sorted(want - got)}")
        w(f"-- tdcae C8-C11 vis 证据: 修改(jsid_modify)={vis_of('tdcae','jsid_modify')} "
          f"批量修改(jsid_import)={vis_of('tdcae','jsid_import')} 确认可报盘(jsid_commit)={vis_of('tdcae','jsid_commit')} "
          f"过月撤销(btn_gycx)={vis_of('tdcae','btn_gycx')}(C8/C9 自隐=false·C10/C11 旧活=true)")
        # O3 knbj 弹窗 C13/C14(jsid_close 硬断言·toolbar 自定义标签解析后不可及=信息记录)
        ok("O3", "knbj弹窗 jsid_close在DOM", "jsid_close" in ids("tdcae_dialog_knbj"),
           f"close={'jsid_close' in ids('tdcae_dialog_knbj')} tbar={inv.get('tdcae_dialog_knbj', {}).get('toolbar_export')}"
           f"(toolbar 自定义标签 dojo 解析后属性不可及·C14 承载位以 484 裁④ jsp:76 静态锚为准)")
        # O4 tdhm 14 键(C28-C41)
        want = {"id_zz", "id_yj", "id_wt", "jsid_history", "jsid_history1", "jsid_xj", "jsid_tb93",
                "jsid_tc91", "jsid_tc97", "id_hk", "jsid_tc93", "jsid_tc9f", "jsid_export1", "jsid_export2"}
        got = want & ids("tdhm")
        ok("O4", "tdhm 14键在DOM", len(got) == 14, f"{len(got)}/14 缺={sorted(want - got)}")
        # O5 tdhy 6 键硬断言(#27-#32)+btn_view1(费用清单 :2585)=tab 懒加载 DOM 不可及如实记录
        want = {"btn_tab4_print", "btn_tab5_print", "btn_tab6_print", "btn_tab7_print",
                "btn_tab8_print", "btn_tab11_print"}
        got = want & ids("tdhy")
        ok("O5", "tdhy 六转款汇总键在DOM", len(got) == 6, f"{len(got)}/6 缺={sorted(want - got)}"
           f" btn_view1在DOM={'btn_view1' in ids('tdhy')}(源 :2585 静态锚在证·tab 懒加载如实申报)")
        # O6-O10 自隐五件 display:none 复验(S1-S5·present+invisible)
        for step, pgname, bid, tag in [
            ("O6", "tdcax", "jsid_import", "S1 tdcax批量修改"),
            ("O7", "tdcbe", "btn_gycx", "S2 tdcbe撤销过月"),
            ("O8", "tdcag", "btn_gycx", "S3 tdcag gycx"),
            ("O9", "tdcbo", "btn_gycx", "S4 tdcbo gycx"),
            ("O10", "tdcbn", "jsid_print", "S5 tdcbn jsid_print"),
        ]:
            v = vis_of(pgname, bid)
            ok(step, f"{tag} DOM在+不可见", v is False,
               f"id={bid} 在DOM={v is not None} vis={v}(预期 False=自隐)")
        # O11 tdcc btn_del(#39 票面)+tdcd 零删除
        ok("O11", "tdcc btn_del在DOM+tdcd无删除", "btn_del" in ids("tdcc") and "删除" not in lbls("tdcd"),
           f"tdcc_del={'btn_del' in ids('tdcc')} tdcd删除钮={'删除' in lbls('tdcd')}")
        # O12 tdcq 4 view(#23-#26)
        want = {"jsid_vhd", "jsid_view", "jsid_view1", "jsid_view2"}
        got = want & ids("tdcq")
        ok("O12", "tdcq 4view键在DOM", len(got) == 4, f"{len(got)}/4 缺={sorted(want - got)}")
        # O13 tdcl 5 键(#18-#22)
        want = {"id_sb", "jsid_modify_current", "id_export", "jsid_export2", "jsid_export4"}
        got = want & ids("tdcl")
        ok("O13", "tdcl 5键在DOM", len(got) == 5, f"{len(got)}/5 缺={sorted(want - got)}")
        # O14 tdcas 2 键(#16-#17)
        ok("O14", "tdcas 两导出键在DOM", {"jsid_export1", "jsid_export2"} <= ids("tdcas")
           and "导出非居民薪金所得" in lbls("tdcas") and "导出劳务报酬所得" in lbls("tdcas"),
           f"labels={'导出非居民薪金所得' in lbls('tdcas')}/{('导出劳务报酬所得' in lbls('tdcas'))}")
        # O15 tdix jsid_gzmx(#38)
        ok("O15", "tdix jsid_gzmx在DOM", "jsid_gzmx" in ids("tdix"), f"ids样={sorted(ids('tdix'))[:8]}")
        # O16 tdbo 打印族 5 键(C16-C20·label 模糊匹配)
        L = " ".join(lbls("tdbo"))
        hit = [k for k in ["解除证明书", "生活补助", "失业登记", "转出户口", "转出档案"] if k in L]
        ok("O16", "tdbo 打印/转出族 5 形在DOM", len(hit) == 5, f"命中={hit}")
        # O17 tdbr grid_1 在页(#37 面承载·toolbar export 信息记录)
        ok("O17", "tdbr grid_1在页", "grid_1" in ids("tdbr"),
           f"tbar={inv.get('tdbr', {}).get('toolbar_export')} widgets样={sorted(ids('tdbr'))[:8]}")
        # O18 tdcaz jsid_export 在页(#35/#36 面承载·toolbar export 信息记录)
        ok("O18", "tdcaz jsid_export在页", "jsid_export" in ids("tdcaz"),
           f"tbar={inv.get('tdcaz', {}).get('toolbar_export')} widgets样={sorted(ids('tdcaz'))[:8]}")
        # O19 tdaa 附件管理(C22)
        ok("O19", "tdaa 附件管理形在DOM", "附件管理" in " ".join(lbls("tdaa")),
           f"labels样={sorted(lbls('tdaa'))[:8]}")
        w(f"-- 8091 pageerror={errs[:3] if errs else '无'}")
    else:
        # ══ 新侧 N 腿 ══
        TABS = ["社保报增", "社保报减", "市医保报减", "公积金报减", "省医保报增", "市医保报增", "省医保报减", "省工伤报减"]
        pg.goto(f"{BASE}/?tab=report", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(2500)
        rep = {}
        shot = {"ax": None, "be": None, "a": None}
        for lab in TABS:
            key = {"社保报增": "a", "社保报减": "b", "市医保报减": "af", "公积金报减": "ag",
                   "省医保报增": "ax", "市医保报增": "ay", "省医保报减": "be", "省工伤报减": "bo"}[lab]
            try:
                pg.locator(".el-tabs__item", has_text=lab).first.click(timeout=5000)
                pg.wait_for_timeout(500)
                rep[key] = json.loads(pg.evaluate(JS_NEW))
                if key in shot:
                    shot[key] = f"{WORK}/shots/539_{RUN}_{key}.png"
                    pg.screenshot(path=shot[key], full_page=False)
            except Exception as e:
                rep[key] = {"error": str(e)[:120]}
        data["report_tabs"] = {k: [b for b in v if isinstance(b, dict)] for k, v in rep.items()}
        for k, v in rep.items():
            if isinstance(v, list):
                live = [(b["t"], b["d"]) for b in v if b["v"]]
                w(f"-- report/{k}: 按钮={len(live)} {live}")

        def tab(key): return [b for b in rep.get(key, []) if isinstance(b, dict)]

        # R1 ax 叶: 8 闭账键 LIVE 旁证+S1 占位形状
        axb = {b["t"]: b for b in tab("ax") if b["v"]}
        live_keys = ["导出新参保", "跨年补缴名单", "转入", "网格导出", "清空条件", "重置"]
        miss = [k for k in live_keys if k not in axb or axb[k]["d"]]
        ngzb = sum(1 for b in tab("ax") if b["v"] and b["t"] == "生成工资表")  # 同名双键(gzb 过程+gzbprint 打印版)须列表计数·dict 坍缩课
        ph = axb.get("过月撤销/批量修改/导入", {})
        ph2 = axb.get("确认可报盘", {})
        ok("R1", "report/ax 八键LIVE旁证+S1占位disabled", not miss and ngzb >= 2
           and ph.get("d") is True and ph2.get("d") is True,
           f"闭账键缺={miss} 生成工资表×{ngzb} S1占位disabled={ph.get('d')} 确认可报盘disabled={ph2.get('d')}")
        # R2 be 叶: 乙一 be3 LIVE 旁证+S2 占位形状(无网格导出=旧无此键)
        beb = {b["t"]: b for b in tab("be") if b["v"]}
        ok("R2", "report/be 导出/清空/重置LIVE+S2占位disabled+零网格导出",
           all(t in beb and not beb[t]["d"] for t in ["导出", "清空条件", "重置"])
           and beb.get("过月撤销/批量修改/导入", {}).get("d") is True and "网格导出" not in beb,
           f"导出LIVE={'导出' in beb} S2disabled={beb.get('过月撤销/批量修改/导入', {}).get('d')} 网格导出在={'网格导出' in beb}")
        # R3 a 叶: #1-#7 全缺
        ok("R3", "report/a tdca七键全缺", *absent(tab("a"),
           ["导出新参保", "导出续保", "增员申报表", "新系统增员报盘", "已申报", "未申报", "跨年补缴名单"], "a"))
        # R4 b 叶: C1-C7 全缺
        ok("R4", "report/b tdcb七键全缺", *absent(tab("b"),
           ["清空条件", "重置", "导出", "减员申报表", "新系统减员报盘", "已申报", "未申报"], "b"))
        # R5-R9 宿主面
        def page_inv(tabname):
            pg.goto(f"{BASE}/?tab={tabname}", wait_until="networkidle", timeout=30000)
            pg.wait_for_timeout(2200)
            return json.loads(pg.evaluate(JS_NEW))
        hzb = page_inv("hz")
        data["hz"] = hzb
        ok("R5", "hz tdck六键+C8-C12全缺", *absent(hzb,
           ["导出省补缴", "导出市补缴", "情况说明", "跨年补缴名单", "查看启封名单", "导出基数申报",
            "批量修改", "确认可报盘", "过月撤销", "确认提交"], "hz"))
        qrb = page_inv("query")
        data["query"] = qrb
        ok("R6", "query hm十四键全缺(按钮文本域)", *absent(qrb,
           ["终止记录查看", "应届生档案人员查询", "委托档案人员查询", "历史合同信息", "合同签订记录",
            "历史险金查询", "结算单元信息", "折子信息", "档案信息", "户口信息", "费用结算信息",
            "大学生就业协议信息", "用工备案增员报盘", "用工备案减员报盘"], "query"))
        scb = page_inv("social")
        data["social"] = scb
        c1, e1 = absent(scb, ["转款汇总表", "费用清单", "处理", "取消处理", "基数调整转款"], "social")
        has_exp = any(b["t"] == "报盘导出" and b["v"] and not b["d"] for b in scb)
        ok("R7", "social 六族键全缺+报盘导出LIVE异键在役", c1 and has_exp, f"{e1} 报盘导出LIVE={has_exp}")
        jsb = page_inv("jishu")
        data["jishu"] = jsb
        ok("R8", "jishu imp5+hd4键全缺", *absent(jsb,
           ["导入失败数据查询", "本年度基数维护", "按社保单位导出基数调整名册", "社保缴费基数",
            "医保缴费基数", "查看基数确认名单", "查看超出上下限名单", "查看未申报基数名单", "查看未生效名单"], "jishu"))
        del_btns = [b["t"] for b in jsb if b["v"] and b["t"] == "删除"]
        w(f"-- jishu 删除精确文本活钮={del_btns}(#39 ②判 A 副证·sx 区归零)")
        for tname, keys, tag in [
            ("insure", ["网格导出", "修改"], "#37/C21"),
            ("yue", ["垫付汇总表", "网格导出"], "#35/#36"),
            ("salary", ["工资明细"], "#38"),
            ("tax", ["导出非居民薪金所得", "导出劳务报酬所得"], "#16/#17"),
            ("emplq", ["打印解除证明书", "打印生活补助表", "打印失业登记证明书", "转出户口", "转出档案"], "C16-C20"),
            ("unitagr", ["附件管理"], "C22"),
        ]:
            bb = page_inv(tname)
            data[tname] = bb
            ok("R9", f"{tname} {tag} 全缺", *absent(bb, keys, tname))
        data["shots"] = shot
        w(f"-- pageerror={errs[:3] if errs else '无'}")

    out.close()
    json.dump(data, open(JSN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    br.close()

print(f"== SUMMARY {RUN}: PASS={NP} FAIL={NF} log={LOG}")
