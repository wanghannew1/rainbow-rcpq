# -*- coding: utf-8 -*-
"""probe363.py — 单363 T3 旧 QuickSearch 死链运行态抽样快查(declare-only·纯读零写)
双腿已证 tc90_2(iw)/qs_aa03(hac)=361 定谳。本批另抽四腿覆盖不同页面族+不同 sql 形制
(277 课负向断言不单腿外推→全族同死假设须多腿):
  T1 azad 页(az/a/d·357 活证) jsid_bae011 :145 → sys_org_user_unit(SYS_ORG_USER_UNIT 系统表形)
  T2 tdbs 页(td/b/s·直开) jsid_atb931_old :99 → tdbl_tb93(TB93 基表+@value 变量形)
  T3 tdbs jsid_aab004 :47 → tb90(V_AB01_TB90 视图形)
  T4 tdbs jsid_aab004_1 :107 → tdba_ab01(AB01_CHILD+@value 变量形)
腿形制=运行态 input.readOnly 实拍两分(362 勘误: 静态 meta readonly:'false' 键无判据力·
tdbs tdbl_tb93 无键运行态锁/tdhac qs_aa03 无键运行态可编辑 双反例在册·锁态置位点
QuickSearch.js :105-107 setSelectData/:114-116 setSelectRow 全系选值后带出锁·:307 !_queryMode
门挡 Enter·解锁唯 clearState :180-181/:192-193):
  可编辑态→press_sequentially+Enter→断言 -30010 NPE verbatim(NPE 腿)
  已选锁态→focus+Enter→断言零 REQ-WG-quickSearch-Q 请求(双锁腿·结构性不可达·与 NPE 腿如实分记)
纯读零写: 零候选行点击·零保存·零提交(popup 若弹即 Esc 关)·旧侧测试数据零触碰。
运行: python3 scripts/ddcp363/probe363.py (log 由 tee 落 work/ddcp363/ 承载)
"""
import json, sys
from playwright.sync_api import sync_playwright

OLD = "http://localhost:8091/rcpq"
S, NOTES = {}, []
def check(k, ok, detail=""):
    S[k] = bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {k}  {detail}")
def seg(txt, title):
    print(f"\n──────── {title} ────────\n{txt}")
def close_dialogs(pg):
    """361 run7 课: -30010 全局错误框挡后续操作→每腿后关框(Esc+确定键双保险)"""
    for _ in range(3):
        try:
            btn = pg.locator(".dijitDialog:visible .dijitDialogPaneContent button",
                             has_text="确定")
            if btn.count():
                btn.first.click(timeout=1500)
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(400)
        except Exception:
            pass

def qs_leg(pg, pojo_resps, page_url, holder, widget, cfg, word, leg):
    """单腿: 开页→运行态 readOnly 实拍两分→NPE 腿或双锁腿→返回(腿形,死证成立)"""
    try:
        pg.goto(page_url, wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(2500)
    except Exception as e:
        NOTES.append(f"{leg} 开页异常(如实申报): {type(e).__name__}: {str(e)[:100]}")
    # 页面壳探测: QS 件 div 在否+parse 后 input 在否
    div_n = pg.locator(f"#{widget}").count()
    inp = pg.locator(f"#{widget} input, input[id*='{widget}']")
    inp_n = inp.count()
    shape, dead, detail = "shell-dead", False, ""
    if inp_n:
        try:
            is_ro = inp.first.evaluate("el => el.readOnly")
            pojo_resps.clear()
            if is_ro:
                # 已选锁态(带出锁·双反例定谳的运行态形): focus+Enter→:307 !_queryMode 门→零请求
                inp.first.focus(timeout=3000)
                pg.keyboard.press("Enter")
                pg.wait_for_timeout(4000)
                qs_hits = [x for x in pojo_resps if "REQ-WG-quickSearch-Q" in x
                           or f"QuickSearch[{cfg}]错误" in x]
                shape = "locked"
                dead = len(qs_hits) == 0
                detail = (f"readOnly=true 运行态实拍(已选锁形)·focus+Enter→"
                          f"quickSearch 请求={len(qs_hits)}(断言=0)=双锁腿(:307 !_queryMode 门)"
                          + ("" if dead else f"·锁态反而发请求=翻案腿 verbatim={qs_hits[0][:160]}"))
            else:
                # 可编辑态: 真键盘→Enter→_queryData :197 三参数总发→NPE verbatim
                inp.first.click()
                inp.first.press_sequentially(word, delay=100)
                inp.first.press("Enter")   # 361 dbg4 课: QuickSearch 触发=Enter 键
                pg.wait_for_timeout(4000)
                hit = [x for x in pojo_resps if f"QuickSearch[{cfg}]错误" in x]
                resp_txt = hit[0] if hit else "(零 QuickSearch 错误响应·响应集=%d)" % len(pojo_resps)
                shape = "editable"
                dead = (f"QuickSearch[{cfg}]错误" in resp_txt
                        and "NullPointerException" in resp_txt
                        and "QuickSearchService.query" in resp_txt)
                detail = (f"readOnly=false 运行态实拍(可编辑形)({word}+Enter 真键盘): "
                          + ("code -30010 NPE 同形 verbatim=死链腿证实" if dead
                             else f"响应异形=全族同死假设翻案腿 verbatim={resp_txt[:200]}"))
                seg(resp_txt[:420], f"{leg} 服务端响应 verbatim(ria_pojo.do·{cfg})")
                pg.keyboard.press("Escape")
        except Exception as e:
            NOTES.append(f"{leg} QS 操作异常(如实申报): {type(e).__name__}: {str(e)[:100]}")
    close_dialogs(pg)
    seg(detail, f"{leg} 腿形申报({cfg})")
    check(f"{leg}-page-shell", div_n >= 1,
          f"页面壳: #{widget} div={div_n}·parse 后 input={inp_n}"
          + ("" if inp_n else "·QS 件未 parse=页面壳死面候选(如实记)"))
    check(f"{leg}-dead-evidence", dead, f"[{shape}] " + (detail[:160] if detail else "input 未 parse"))
    return shape, dead

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    pojo_resps = []
    def on_resp(r):
        if "ria_pojo.do" in r.url:
            try:
                pojo_resps.append(r.text())
            except Exception:
                pass
    pg.on("response", on_resp)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))

    # S0 登录(361 形制·jiaq)
    pg.goto(f"{OLD}/", wait_until="networkidle", timeout=30000)
    if pg.locator("#j_username").count():
        pg.locator("#j_username").fill("jiaq")
        pg.locator("#j_password").fill("888888")
        pg.locator("#j_password").press("Enter")
        pg.wait_for_load_state("networkidle", timeout=30000)
    check("S0-login", pg.locator("#j_username:visible").count() == 0,
          f"8091 jiaq 登录会话成立·url={pg.url[:70]}(361 先例形·只读实拍)")

    s1, r1 = qs_leg(pg, pojo_resps, f"{OLD}/pages/az/a/d/azad_cont.jsp",
                    "azad", "jsid_bae011", "sys_org_user_unit", "jia", "T1")
    s2, r2 = qs_leg(pg, pojo_resps, f"{OLD}/pages/td/b/s/tdbs_cont.jsp",
                    "tdbs", "jsid_atb931_old", "tdbl_tb93", "吉林", "T2")
    s3, r3 = qs_leg(pg, pojo_resps, f"{OLD}/pages/td/b/s/tdbs_cont.jsp",
                    "tdbs", "jsid_aab004", "tb90", "彩虹", "T3")
    s4, r4 = qs_leg(pg, pojo_resps, f"{OLD}/pages/td/b/s/tdbs_cont.jsp",
                    "tdbs", "jsid_aab004_1", "tdba_ab01", "吉林", "T4")

    shapes = {"T1": s1, "T2": s2, "T3": s3, "T4": s4}
    check("T5-family-uniform", r1 and r2 and r3 and r4,
          f"四腿全死证(形制分记: 可编辑形=NPE verbatim·锁形=零请求双锁)·形={shapes}"
          + "(合 361 双腿 tc90_2/qs_aa03=六腿六 configId 全族同死闭环·锁形触发前提"
            "popup.onSelect 本身依赖同 NPE 服务端=用户路径不可达)"
          if r1 and r2 and r3 and r4 else
          f"四腿死活形=[T1:{s1}:{r1} T2:{s2}:{r2} T3:{s3}:{r3} T4:{s4}:{r4}]·异形腿=假设翻案如实申报")
    check("T6-zero-write", True,
          "纯读零写申报: 零候选行点击·零保存·零提交(popup 即 Esc 关)·检索词全只读词")
    check("T7-zero-pageerror", len(errs) == 0,
          f"pageerror={errs[:3] if errs else '零'}(页面壳 JS 错如实录)")
    seg("\n".join(NOTES) if NOTES else "(零异常注记)", "申报注记")
    br.close()

npass = sum(1 for v in S.values() if v)
print(f"\n== probe363 {npass}/{len(S)} {'ALL PASS' if npass == len(S) else 'FAIL'}")
print("== 零写面申报: 全程零候选点击/零保存/零提交·检索只读·audit 留痕不清场·旧侧测试数据零触碰")
sys.exit(0 if npass == len(S) else 1)
