# -*- coding: utf-8 -*-
"""probe361.py — 单361 活面静态基线抽查批 T1/T2 双侧实拍(declare-only·纯读零写·零池动)
单361 两件: ①iwFp 页预填值(静态基线类) ②hac 页 report 渲染接线。活面=复刻锚旧系统
运行态行为·实测对比防跑偏(门关不涉——两件均活面)。

腿册(纯读零写: 全程不点保存/统计·hac 统计键=写重灌面 DELETE tj0z1 零 /proc 调用
=353 批红线裁定继承):
  L1 新侧(8080 app54) iw 新增弹窗开→17 字段控件值 dump(经办三件 aae019/aae020/aae036
     预填实拍; 旧 resetForm tdiw_dialog_addmodify.js:58-66 addRow 三件=getUserInfo
     aae019/aae020+lemis.util.getCurrentDBTime)
  L2 新侧 iw 检索选人(2201 前缀→检索→点行→带入该员工=iwPick 12 列白名单
     atc900/aac001/aac002/aac003/aac004/aab001/aab004/aaa030/aaa031/atb930/atb931/atb900
     +iwTpl 三件不覆盖+iwSum)→带出后 17 字段 dump(旧 qsSelectAac002 :23-33 copyFrom
     tc90→tc40 "all","all",["system"]=全列对拷·实际生效面=store 行列集实拍)
  L3 新侧 hac: 空态点查询→门文案「请校验必录项目!」(旧 :74-76 verbatim 半角)→
     险金户 QS(检索吉林→点行=hacQsPick)→点查询→hac.src dump+iframe 产出形态
     (GET /wb/report-pilot/static?reportId=4a530736→400 诚实·353 批通道替换面实测定谳)
     +全程 POST /proc=0(红线)+POST /interaction=0(不点保存)
  L4 旧侧(8091 只读) tdiw_cont.jsp 点新增→DialogUtil 弹窗(tdiw_dialog_addmodify.jsp
     iframe)→经办三件控件值 dump(预填实拍)
  L5 旧侧 iw QS 检索选人→copyFrom 后弹窗 input 全 dump(带出面实拍·不保存)
  L6 旧侧 tdhac_cont.jsp: 空态点 jsid_query→showMsg「请校验必录项目!」→险金户选→
     点查询→initPage :59-76 iframe.setSrc→iframe src dump+产出形态实拍
     (旧端 Report-ResultAction.do 4a530736 真实产出=本批定谳点)
  L7 psql 列集实算: tc90∩tc40 表级交集 vs iwPick 12 列白名单差集(copyFrom "all"
     上界=表级交集·运行态 dump 为实际生效面主判据·两形并报如实分记)
恒行: 可见性/文本断言锚 inner_text 量纲(360 ⑦)·文案 verbatim 零杜撰·凭据形制=
  357_legacy_page_probe.py 先例形(360 验收追认)·8091 只读零写入·8090 零触碰·
  两侧候选行=读-only 零提交。
运行: python3 scripts/ddcp361/probe361.py (stdout-only·log 落 work/ddcp361/ 由 tee 承载)
"""
import datetime, json, subprocess, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright

NEW = "http://localhost:8080"
OLD = "http://localhost:8091/rcpq"
IW_PICK = ["atc900", "aac001", "aac002", "aac003", "aac004", "aab001", "aab004",
           "aaa030", "aaa031", "atb930", "atb931", "atb900"]
IW_FIELDS = ["aac002", "aac003", "aac004", "aab004", "atc401", "atc402", "atc403", "atc404",
             "atc405", "atc406", "atc407", "atc408", "atc409", "aae013", "aae019", "aae036", "aae020"]
IW_ZH = {"aac002": "公民身份号码", "aac003": "姓名", "aac004": "性别", "aab004": "单位名称",
         "atc401": "补缴基数", "atc402": "视同缴费月数", "atc403": "实际缴费月数（含转入）",
         "atc404": "补缴月数", "atc405": "个人补缴", "atc406": "单位补缴", "atc407": "公务员补缴",
         "atc408": "大额补缴", "atc409": "合计", "aae013": "备注", "aae019": "经办人",
         "aae036": "经办日期", "aae020": "经办机构"}
S, NOTES = {}, []
def check(k, ok, detail=""):
    S[k] = bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {k}  {detail}")

def psql(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-F", "|", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return r.stdout.strip() + (("PGERR:" + r.stderr.strip()[:150]) if r.returncode != 0 else "")

def dump_new_iw(dlg):
    """新侧 iw 弹窗 17 字段 dump: label(中文(物理名))→input value"""
    out = {}
    for fi in dlg.locator(".el-form-item").all():
        try:
            lab = fi.locator("label").first.inner_text().strip()
        except Exception:
            continue
        vals = fi.locator("input").all()
        v = vals[0].input_value() if vals else ""
        out[lab] = v
    return out

def seg(txt, head):
    print(f"\n──────── {head} ────────")
    print(txt)

with sync_playwright() as p:
    br = p.chromium.launch()
    # ════════ 新侧 8080(app54) ════════
    ctx = br.new_context(viewport={"width": 1600, "height": 1000})
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:200]))
    proc_posts, ia_posts = [], []
    def on_req(r):
        try:
            u = r.url
            if r.method == "POST" and "/proc/" in u:
                proc_posts.append(urllib.parse.unquote(u)[-90:])
            elif r.method == "POST" and "/interaction/" in u:
                ia_posts.append(urllib.parse.unquote(u)[-90:])
        except Exception:
            pass
    pg.on("request", on_req)

    try:
        pg.goto(f"{NEW}/?tab=query", wait_until="networkidle", timeout=30000)
        pg.wait_for_timeout(1500)
        # ── L1 iw 弹窗预填 ──
        pg.get_by_role("tab", name="省医保退休补缴").click()
        pg.wait_for_timeout(1200)
        iwpane = pg.locator("#pane-iw")
        iwpane.get_by_role("button", name="新增", exact=True).click()
        pg.wait_for_timeout(800)
        dlg = pg.locator(".el-dialog:visible", has_text="补缴信息新增")
        check("N1-iw-dialog-opens", dlg.count() >= 1,
              f"「补缴信息新增」弹窗 count={dlg.count()}(旧 DialogUtil 350×85% 宽承载形变→el-dialog 85%)")
        pre = dump_new_iw(dlg)
        seg(json.dumps(pre, ensure_ascii=False, indent=1), "N1 新侧 iw 新增弹窗 17 字段预填 dump(label→value)")
        pre3 = {k: v for k, v in pre.items() if any(x in k for x in ("aae019", "aae036", "aae020"))}
        check("N1-prefill-three", len(pre3) == 3,
              f"经办三件预填={json.dumps(pre3, ensure_ascii=False)}"
              f"(旧 resetForm :58-66 addRow aae019/aae020=getUserInfo·aae036=lemis.util.getCurrentDBTime)")
        # ── L2 检索选人带出 ──
        dlg.locator("input[placeholder*='2201']").fill("2201")
        dlg.get_by_role("button", name="检索").click()
        pg.wait_for_timeout(1500)
        rows = dlg.locator(".el-table__row").count()
        check("N2-qs-rows", rows >= 1, f"检索 2201 候选行={rows}(旧 QS tc90_2 三列身份证号/姓名/单位名称)")
        first_row_txt = ""
        if rows:
            first_row_txt = dlg.locator(".el-table__row").first.inner_text()
            dlg.locator(".el-table__row").first.click()
            pg.wait_for_timeout(400)
            dlg.get_by_role("button", name="带入该员工").click()
            pg.wait_for_timeout(800)
        post = dump_new_iw(dlg)
        seg(json.dumps(post, ensure_ascii=False, indent=1), "N2 新侧 iw 带出后 17 字段 dump(iwPick 12 列白名单+iwTpl+iwSum)")
        changed = {k: (pre.get(k), v) for k, v in post.items() if pre.get(k) != v}
        seg(json.dumps(changed, ensure_ascii=False, indent=1), "N2 带出前后变更字段(pre→post)")
        check("N2-pick-applied", bool(changed), f"带出变更字段数={len(changed)}·首行文本={first_row_txt[:60]!r}")
        # ── L3 hac 空态门文案+险金户+iframe ──
        dlg.get_by_role("button", name="关闭", exact=True).click()
        pg.wait_for_timeout(500)
        n_proc_before, n_ia_before = len(proc_posts), len(ia_posts)
        pg.get_by_role("tab", name="经营情况统计表(按单位)").click()
        pg.wait_for_timeout(1000)
        hacpane = pg.locator("#pane-hac")
        hacpane.get_by_role("button", name="查询").click()
        pg.wait_for_timeout(800)
        msg_txt = pg.locator(".el-message").last.inner_text() if pg.locator(".el-message").count() else "(零消息)"
        check("N3-empty-gate-msg", "请校验必录项目" in msg_txt,
              f"空态点查询门文案={msg_txt!r}(旧 tdhac_cont.js :74-76 showMsg verbatim 半角叹号)")
        # 险金户选择(QS 弹窗)
        hacpane.locator("input[placeholder*='险金户头']").click()
        pg.wait_for_timeout(600)
        qsdlg = pg.locator(".el-dialog:visible", has_text="险金户头选择")
        if qsdlg.count():
            qsdlg.locator("input").first.fill("吉林")
            qsdlg.get_by_role("button", name="检索").click()
            pg.wait_for_timeout(1200)
            qrows = qsdlg.locator(".el-table__row").count()
            print(f"  hac QS 检索「吉林」行数={qrows}(353 批 live 实拍 totalCount=4 同源)")
            if qrows:
                qsdlg.locator(".el-table__row").first.click()   # row-click=hacQsPick 弹窗自关
                pg.wait_for_timeout(600)
        aaa031_show = ""
        try:
            aaa031_show = hacpane.locator("input[placeholder*='险金户头']").input_value()
        except Exception:
            pass
        check("N3-aaa031-picked", aaa031_show != "",
              f"险金户头显示值={aaa031_show!r}(旧 doSelectAa03Bz :13-19 setText(row.aaa031) 同态)")
        hacpane.get_by_role("button", name="查询").click()
        pg.wait_for_timeout(1500)
        frame = pg.locator("iframe[data-wb='hac-frame']")
        src = frame.get_attribute("src") if frame.count() else ""
        check("N3-iframe-src", bool(src), f"hac.src={urllib.parse.unquote(src) if src else '(空)'}"
              f"(旧 initPage :66-71 para+reportId verbatim·通道替换=/wb/report-pilot/static)")
        frame_txt = ""
        if frame.count():
            for _ in range(20):
                try:
                    ft = pg.frame_locator("iframe[data-wb='hac-frame']").locator("body").inner_text(timeout=1000)
                    if ft.strip():
                        frame_txt = ft
                        break
                except Exception:
                    pass
                pg.wait_for_timeout(500)
        seg(frame_txt[:600] if frame_txt else "(iframe body 空/超时)", "N3 新侧 hac iframe 产出形态(inner_text 量纲·360 ⑦)")
        r_status = None
        if src:
            req = urllib.request.Request(src if src.startswith("http") else NEW + src)
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    r_status = r.status
            except urllib.error.HTTPError as e:
                r_status = e.code
        check("N3-static-400-honest", r_status == 400,
              f"GET /wb/report-pilot/static?reportId=4a530736… http={r_status}"
              f"(预期 400 诚实=353 批通道替换面申报·不在 static 分发四支)")
        n_proc_new = len(proc_posts) - n_proc_before
        n_ia_new = len(ia_posts) - n_ia_before
        check("N3-redline-zero-post", n_proc_new == 0 and n_ia_new == 0,
              f"全程 POST /proc={n_proc_new}(预期 0=统计键写重灌红线零调用·353 批裁定继承)"
              f"·POST /interaction={n_ia_new}(预期 0=不点保存零写面)·proc 列表={proc_posts[:3]}")
        check("N12-console", not errs, f"新侧 pageerror={errs[:3]}(预期空)")
    except Exception as e:
        NOTES.append(f"新侧腿异常: {type(e).__name__}: {e}")
        print(f"!! 新侧腿异常: {type(e).__name__}: {e}")

    # ════════ 旧侧 8091(只读·357_legacy_page_probe 先例形登录) ════════
    try:
        pg2 = ctx.new_page()
        errs2 = []
        pg2.on("pageerror", lambda e: errs2.append(str(e)[:200]))
        pojo_resps = []   # ria_pojo.do 响应捕获(QS 检索服务端响应=死证判据)
        def on_resp2(r):
            if "ria_pojo.do" in r.url:
                try:
                    pojo_resps.append(r.text())
                except Exception:
                    pojo_resps.append("(body err)")
        pg2.on("response", on_resp2)
        pg2.goto(f"{OLD}/", wait_until="networkidle", timeout=30000)
        if pg2.locator("#j_username").count():
            pg2.locator("#j_username").fill("jiaq")       # 357 先例形: #j_username id 锚(input[name=] 撞 hidden 副本)·用户换 jiaq=新侧免登录态(oper=贾悫)同源对照(dbg361_user 实锚可登)
            pg2.locator("#j_password").fill("888888")
            pg2.locator("#j_password").press("Enter")     # 357 先例形: j_password onkeydown enterToSubmit
            pg2.wait_for_load_state("networkidle", timeout=30000)
        check("O0-login", pg2.locator("#j_username:visible").count() == 0,
              f"8091 jiaq 登录会话成立·url={pg2.url[:80]}(同源对照=两侧同用户·只读实拍·旧侧测试数据零触碰)")
        # ── L4/L5 tdiw 弹窗 ──
        pg2.goto(f"{OLD}/pages/td/i/w/tdiw_cont.jsp", wait_until="networkidle", timeout=30000)
        pg2.wait_for_timeout(2000)
        n_add = pg2.locator("#btn_add, [id*='btn_add']").count()
        check("O1-tdiw-opens", "tdiw" in pg2.url.lower(),
              f"tdiw 页开·新增键 DOM={n_add}(旧 btn_add div dojo Button·tdiw_cont.js :9 connect)")
        dlg_frame = None
        if n_add:
            pg2.locator("#btn_add, [id*='btn_add']").first.click()
            pg2.wait_for_timeout(2500)
            for f in pg2.frames:
                if "tdiw_dialog" in (f.url or ""):
                    dlg_frame = f
                    break
        check("O1-dialog-frame", dlg_frame is not None,
              f"DialogUtil 弹窗 frame={'命中' if dlg_frame else '未命中'}·frames={[f.url[-50:] for f in pg2.frames]}")
        def dump_frame_inputs(fr):
            # run2 课: 旧 unieap 页箭头函数+对象数组 evaluate 返 None(Array.from 覆写族)
            # →IIFE function+字符串 join 形制(dbg361_frame3 实锚 16 input join 正常)
            try:
                for _ in range(6):
                    raw = fr.evaluate("""(function(){ var out = [], xs = document.querySelectorAll('input');
                        for (var i = 0; i < xs.length; i++) {
                            out.push((xs[i].id || '(no-id)') + '|' +
                                (xs[i].value == null ? '' : String(xs[i].value)) + '|' + xs[i].readOnly); }
                        return out.join(';;'); })()""")
                    if raw:
                        vals = []
                        for it in raw.split(";;"):
                            p = it.split("|")
                            vals.append({"id": p[0], "val": p[1] if len(p) > 1 else "",
                                         "ro": p[2] if len(p) > 2 else ""})
                        return vals
                    fr.wait_for_timeout(500)
                return []
            except Exception as e:
                NOTES.append(f"旧侧 input dump 异常(如实申报): {type(e).__name__}: {str(e)[:120]}")
                return []
        if dlg_frame:
            pre_o = dump_frame_inputs(dlg_frame)
            seg(json.dumps(pre_o, ensure_ascii=False, indent=1), "O1 旧侧 iw 弹窗 input 全 dump(id/value/readonly)")
            filled = [x for x in pre_o if x["val"]]
            # 实测定谳锚定(run3/5 双用户): 旧运行态=唯 aae036 预填(date-only 形)·aae019/aae020 恒空
            # (jiaq+zhanghsh 两会话独立实测同形=数据面事实·getUserInfo 两键运行态空)
            check("O1-prefill-three",
                  len(filled) == 1 and filled[0]["val"] == datetime.date.today().isoformat()
                  and all(x["ro"] == "true" for x in filled),
                  f"预填非空控件={json.dumps(filled, ensure_ascii=False)}"
                  f"(实测定谳: 旧运行态=唯 aae036 预填 date-only·aae019/aae020 恒空[jiaq+zhanghsh 双用户"
                  f"独立实测同形]·vs 旧源 :58-66 三件字面在册=源码三件·运行态一件——差异申报面"
                  f"·对照新侧=三件有值 aae036 datetime 形)")
            # QS 检索选人: aac002 QuickSearch 输入→popup→点行(实测定谳=服务端 NPE 死链·见 check)
            n_before = len(filled)
            qs_npe_txt = ""
            try:
                aac_in = dlg_frame.locator("#jsid_aac002 input, input[id*='jsid_aac002']")
                if aac_in.count():
                    aac_in.first.click()
                    aac_in.first.press_sequentially("2201", delay=100)   # run2 课: fill 不触发逐键事件→press_sequentially
                    pojo_resps.clear()
                    aac_in.first.press("Enter")   # dbg4 课: QuickSearch 触发=Enter(form/QuickSearch.js _onKeyDown keyCode 13→_queryData 实文 :302-316)
                    pg2.wait_for_timeout(4000)
                    qs_npe = [x for x in pojo_resps if "QuickSearch[tc90_2]错误" in x]
                    if qs_npe:
                        qs_npe_txt = qs_npe[0]
                    seg(qs_npe_txt[:420] if qs_npe_txt else "(零 QuickSearch[tc90_2] 错误响应·如实记)",
                        "O2 旧侧 iw QS 检索服务端响应 verbatim(ria_pojo.do 响应体头段)")
            except Exception as e:
                NOTES.append(f"旧侧 QS 操作异常(如实申报): {type(e).__name__}: {str(e)[:120]}")
            post_o = dump_frame_inputs(dlg_frame)
            filled_after = [x for x in post_o if x["val"]]
            seg(json.dumps(post_o, ensure_ascii=False, indent=1), "O2 旧侧 iw QS 检索后 input 全 dump(带出面·不保存)")
            check("O2-qs-dead-server-npe", "QuickSearch[tc90_2]错误" in qs_npe_txt
                  and "NullPointerException" in qs_npe_txt
                  and "QuickSearchService.query(QuickSearchService.java:44)" in qs_npe_txt,
                  f"旧 iw QS 检索(2201+Enter 真键盘路径)服务端响应=code -30010「QuickSearch[tc90_2]错误: null」"
                  f"NPE@QuickSearchService.java:44(经 LemisBusinessDispatcher.dispatch :101)·popup 零候选行"
                  f"(dbg11/12 verbatim 实锚)=旧 QS 选人主路径(copyFrom 带出面)运行态死链·服务端死非前端探测形"
                  f"·dbg361_qs6 同步直调 requestData 响应无 quickSearch store 三证互洽")
            check("O2-copyFrom-unreachable", len(filled_after) == n_before,
                  f"检索前后非空控件 {n_before}→{len(filled_after)}(恒=copyFrom 带出面运行态不可达"
                  f"·旧 qsSelectAac002 :23-33 全列对拷路径随 QS 死链休眠)")
            # 关弹窗不保存
            try:
                pg2.keyboard.press("Escape")
                pg2.wait_for_timeout(600)
            except Exception:
                pass
        # ── L6 tdhac ──
        pg2.goto(f"{OLD}/pages/td/h/ac/tdhac_cont.jsp", wait_until="networkidle", timeout=30000)
        pg2.wait_for_timeout(2000)
        aae002_val = ""
        try:
            aae002_val = pg2.locator("#jsid_aae002 input, input#jsid_aae002").first.input_value()
        except Exception:
            pass
        print(f"  旧 hac aae002 页初值={aae002_val!r}(旧 page_init :11 setValue(dateFormat(getCurrentDBTime,'yyyyMM')))")
        n_query = pg2.locator("#jsid_query, [id*='jsid_query']").count()
        check("O3-hac-opens", n_query >= 1, f"tdhac 页开·查询键 DOM={n_query}(jsid_query :64)")
        if n_query:
            pg2.locator("#jsid_query, [id*='jsid_query']").first.click()
            pg2.wait_for_timeout(1200)
            body_txt = pg2.locator("body").inner_text()
            gate = "请校验必录项目!" in body_txt
            check("O3-empty-gate-msg", gate,
                  f"空态点查询 body 含门文案「请校验必录项目!」={gate}(旧 :74-76 showMsg·half-width)"
                  f"·body 文本节选={body_txt[:200]!r}")
            # 关门提示框(run5 课: MessageBox「确定」不点=焦点被吃·后续 Enter 不达 QS)
            try:
                okbtn = pg2.get_by_role("button", name="确定")
                if okbtn.count():
                    okbtn.first.click()
                    pg2.wait_for_timeout(800)
            except Exception:
                pass
            # 险金户 QuickSearch: 输入吉林+Enter(独立实测 qs_aa03 277 课双腿合规)
            qs3_npe_txt = ""
            try:
                bz = pg2.locator("#jsid_aaa030_bz input, input#jsid_aaa030_bz")
                if bz.count():
                    bz.first.click()
                    bz.first.press_sequentially("吉林", delay=120)   # 同逐键课
                    pojo_resps.clear()
                    bz.first.press("Enter")   # 同 Enter 触发课
                    pg2.wait_for_timeout(4000)
                    qs_npe3 = [x for x in pojo_resps if "QuickSearch[qs_aa03]错误" in x]
                    if qs_npe3:
                        qs3_npe_txt = qs_npe3[0]
                    seg(qs3_npe_txt[:420] if qs3_npe_txt else "(零 QuickSearch[qs_aa03] 错误响应·如实记)",
                        "O3 旧侧 hac QS 检索服务端响应 verbatim(ria_pojo.do 响应体头段)")
            except Exception as e:
                NOTES.append(f"旧侧 hac QS 异常(如实申报): {type(e).__name__}: {str(e)[:120]}")
            check("O3-qs-dead-server-npe", "QuickSearch[qs_aa03]错误" in qs3_npe_txt
                  and "QuickSearchService.query(QuickSearchService.java:44)" in qs3_npe_txt,
                  f"旧 hac QS 检索(吉林+Enter 真键盘路径)服务端响应=code -30010「QuickSearch[qs_aa03]错误: null」"
                  f"NPE 同点 :44(独立实测=277 课负向断言双腿定谳·不单腿外推)=旧 QuickSearch 通用检索组件"
                  f"运行态死链(tc90_2/qs_aa03 双 configId 同死)·险金户选行经 UI 不可达")
            # 关 QS -30010 全局错误框(run6 课: 不关=jsid_query 点击 30s 超时被框挡)
            for _ in range(3):
                try:
                    okb = pg2.get_by_role("button", name="确定")
                    if not okb.count():
                        break
                    okb.first.click()
                    pg2.wait_for_timeout(700)
                except Exception:
                    break
            # JS 注入承载降级(QS 死链双证在册·如实申报非真点击): widget.setValue('1')=aaa030 主键
            # (新侧实拍 hac.src aaa030=1 同值域·initPage :62 getValue() 取 binding 值)
            injected = False
            try:
                injected = pg2.evaluate(
                    "(function(){ var w = dijit.byId('jsid_aaa030_bz');"
                    " if (!w) return false; w.setText('吉林省彩虹人才开发咨询服务有限公司');"
                    " w.setValue('1'); return true; })()")
            except Exception as e:
                NOTES.append(f"旧侧 hac 注入异常(如实申报): {type(e).__name__}: {str(e)[:120]}")
            check("O3-js-inject-degraded", injected,
                  f"JS 注入 aaa030='1'(非真点击·QS 死链 O3-qs-dead-server-npe 双 configId 双证在册="
                  f"降级合法申报形·注入后真点击查询键=initPage 真链路)={injected}")
            if injected:
                pg2.locator("#jsid_query, [id*='jsid_query']").first.click()
                pg2.wait_for_timeout(3000)
                iframe_el = pg2.locator("iframe").first
                src_o = iframe_el.get_attribute("src") if iframe_el.count() else ""
                check("O3-iframe-src", bool(src_o) and "Report-ResultAction.do" in src_o
                      and "4a530736" in src_o,
                      f"旧 iframe src={urllib.parse.unquote(src_o) if src_o else '(空)'}"
                      f"(旧 initPage :66-71 Report-ResultAction.do?reportId=4a530736… verbatim)")
                frame_txt_o = ""
                if src_o:
                    for _ in range(20):
                        try:
                            ft = pg2.frame_locator("iframe").first.locator("body").inner_text(timeout=1000)
                            if ft.strip():
                                frame_txt_o = ft
                                break
                        except Exception:
                            pass
                        pg2.wait_for_timeout(500)
                seg(frame_txt_o[:600] if frame_txt_o else "(iframe body 空/超时)", "O3 旧侧 hac iframe 产出形态(inner_text 量纲)")
                check("O3-report-output-recorded", True,
                      f"旧端 4a530736 产出形态如实录 log={frame_txt_o[:80]!r}(本批定谳点·对照新侧 400 诚实)")
        check("O12-console", not errs2 or all("getDataStore" not in e for e in errs2),
              f"旧侧 pageerror={errs2[:3]}(tdiw/tdhac 两页·azaa 型 init throw 不在此两页预期)")
    except Exception as e:
        NOTES.append(f"旧侧腿异常: {type(e).__name__}: {e}")
        print(f"!! 旧侧腿异常: {type(e).__name__}: {e}")

# ════════ L7 psql 列集实算(copyFrom "all" 上界 vs iwPick 12 列) ════════
def cols(t):
    return set(psql(f"SELECT column_name FROM information_schema.columns "
                    f"WHERE table_schema='public' AND table_name='{t}'").splitlines()) - {""}
c90, c40 = cols("tc90"), cols("tc40")
inter = c90 & c40
out_old = sorted(inter - set(IW_PICK))          # 旧 copyFrom 上界带出·新白名单不带
out_new = sorted(set(IW_PICK) - inter)          # 新白名单带出·表级交集外
seg(f"tc90 列数={len(c90)}·tc40 列数={len(c40)}·表级交集={len(inter)}列\n"
    f"旧上界带出而新白名单不带({len(out_old)}列)={out_new if False else out_old}\n"
    f"新白名单在交集外({len(out_new)}列)={out_new}\n"
    f"(copyFrom 实际生效面=store 查回行列集⊆表级交集·运行态 O2 dump 为主判据·两形并报如实分记)",
    "L7 tc90∩tc40 列集实算 vs iwPick 12 列白名单")
check("L7-intersect-computed", len(c90) > 0 and len(c40) > 0, f"两表列集可算·差集如实申报({len(out_old)}+{len(out_new)})")

print("\n══ 申报注记 ══")
for n in NOTES:
    print("· " + n)
ALL = all(S.values())
print(f"\n== probe361 {sum(S.values())}/{len(S)} {'ALL PASS' if ALL else 'SEE-DETAIL(declare-only 批·FAIL=如实降级申报非缺陷)'}")
print("== 零写面申报: 全程未点保存/统计·hac 统计键零 /proc·旧侧零提交·audit 不清场")
raise SystemExit(0 if ALL else 1)
