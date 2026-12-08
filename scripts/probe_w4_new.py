#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe_w4_new.py — W4 audit 域 11 键对拍·新侧(8080)UI 真点(259 §一)
键面=audit.js 实文(本段亲读: batchPass :192-214 分桶两 confirm/batchNoPass :220-233/
delError :239-249/expbz :254-261 kind=jn/jn1/batchPass2 :529-537 无 confirm 文案
「协议批量审核完成」/openDlg2 :556-570 默认'3'/saveDlg2 :571-589 audit 节+operBae/
load3 :592-605 需手动查询/onMounted 只跑 load/saveDlg3 :651-667 回炉两请求;
'25' 支同步面=prc_COMFIRM_SH.txt 5249-5294 实文(aac002/aac003 两族四表 WHERE AAC001);
'24' 支=5240-5248(AB01→TC90 三字段+atb90r='3')。
夹具=w4_audit_fixtures(两侧同键 9e7 段)。恒行: 夹具域谓词有界·批始重入·fail-fast·
业务面断言+bae 盖章面 R12 登记(bae011=jiaq 系轮次钉板)。
输出: work/ddcp257/w4_new_side.json"""
import base64, json, subprocess, sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, "/home/ubuntu/github/rainbow-rcpq/scripts")
import w4_audit_fixtures as F

NEW = "http://localhost:8080"
W = "/home/ubuntu/github/rainbow-rcpq/work/ddcp257"
AAC002_NEW = "229900196001010099"  # W4A 变更申请新身份证(夹具 tc92.aac002_ 同值)

def pg1(sql):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq",
                        "-t", "-A", "-c", sql],
                       capture_output=True, text=True, timeout=60,
                       env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin",
                            "PGCLIENTENCODING": "UTF8"})
    if r.returncode != 0:
        raise RuntimeError("PG FAIL: " + r.stderr[:200] + " :: " + sql[:80])
    return r.stdout.strip()

out = {"steps": [], "round_values": {}}
def step(name, ok, detail):
    out["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + " :: " + json.dumps(detail, ensure_ascii=False)[:500])
    json.dump(out, open(W + "/w4_new_side.json", "w"), ensure_ascii=False, indent=1)
    if not ok:
        raise SystemExit(f"FAIL-FAST @ {name}")

# ══ N00 批始重入(夹具域有界谓词) ══
for s in F.DEL: pg1(s)
for s in F.INS: pg1(s)
base = {
    "tb91": pg1("SELECT count(*) FROM tb91 WHERE atb910 BETWEEN 90013001 AND 90013010"),
    "view": pg1("SELECT count(*) FROM v_tc90_tb91 WHERE aac003 LIKE '对拍W4%'"),
    "ac10": pg1("SELECT count(*) FROM ac10 WHERE id IN (90010011,90010012,90010013,90010014)"),
    "tc92v": pg1(f"SELECT coalesce(aac003_,'N') FROM tc92 WHERE atc920={F.TC92['w4a']}"),
}
step("N00_fixtures_reentry",
     base["tb91"] == "10" and base["view"] == "6" and base["ac10"] == "4"
     and base["tc92v"] == F.NM["a2"],
     dict(base, verdict="PG 夹具基态就位(9e7 段·tc92 变体列族在)"))

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1700, "height": 1050})
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
    caps = []
    pg.on("request", lambda r: caps.append({"u": r.url[-90:], "post": (r.post_data or "")[:200]})
          if r.method == "POST" and ("/proc/" in r.url or "/interaction/" in r.url) else None)

    def fill_input(label, value):
        """填 el-input(按 label·只认可见 pane 内项——多页签同名 label 防串)"""
        return pg.evaluate(
            """([lab, val]) => {
              const items = [...document.querySelectorAll('.el-form-item')]
                .filter(x => x.offsetParent !== null);
              const it = items.find(x => x.querySelector('label') &&
                x.querySelector('label').textContent.trim() === lab);
              if (!it) return 'no-item';
              const i = it.querySelector('input');
              if (!i) return 'no-input';
              i.value = val; i.dispatchEvent(new Event('input', {bubbles: true}));
              i.dispatchEvent(new Event('change', {bubbles: true}));
              return 'filled=' + i.value;
            }""", [label, value])

    def check_row(cell_text):
        """勾选网格中含指定文本的行 checkbox(el-table 首列 selection·要求恰 1 行)"""
        return pg.evaluate(
            """(txt) => {
              const rows = [...document.querySelectorAll('.el-table__body tr.el-table__row')]
                .filter(r => r.offsetParent !== null);
              const hit = rows.filter(r => r.textContent.includes(txt));
              if (hit.length !== 1) return 'rows=' + hit.length;
              const cb = hit[0].querySelector('.el-checkbox');
              if (!cb) return 'no-checkbox';
              cb.click();
              return 'checked';
            }""", cell_text)

    def confirm_box(expected_text):
        """ElMessageBox.confirm: 断言文案+点确定"""
        box = pg.locator(".el-message-box:visible")
        if box.count() == 0:
            return {"box": "none"}
        txt = box.first.inner_text().replace("\n", " ")
        pg.locator(".el-message-box__btns .el-button--primary").first.click()
        return {"box": txt[:40], "match": expected_text in txt}

    def last_msg():
        # el-message 系 position:fixed → offsetParent 恒 null, 不可用可见性过滤
        return pg.evaluate(
            """(() => { const ms = [...document.querySelectorAll('.el-message')];
                return ms.length ? ms[ms.length-1].textContent.trim() : 'no-msg'; })()""")

    def tab_btn(text):
        pg.locator("button:visible", has_text=text).first.click()

    # ══ N01 页面就绪(tdbd 深链接·onMounted 只跑 load()) ══
    pg.goto(NEW + "/?tab=audit&sub=tdbd", wait_until="load", timeout=45000)
    pg.wait_for_timeout(1200)
    ready = pg.evaluate(
        "(() => document.body.textContent.includes('批量审核通过') ? 'ready' : 'no-btn')()")
    step("N01_page_ready", ready == "ready", {"ready": ready, "err": errs[:2]})

    # ══ N02 W4A '25' tab1 普通桶 UI(P1 '25' 支 5249-5294: aac002/aac003 两族四表同步) ══
    step("N02a_fill", "filled=对拍W4甲" == fill_input("姓名", F.NM["a"]), {"label": "姓名"})
    tab_btn("查询")
    pg.wait_for_timeout(1500)
    n_rows = pg.evaluate(
        "(() => [...document.querySelectorAll('.el-table__body tr.el-table__row')]"
        ".filter(r => r.offsetParent !== null).length)()")
    step("N02b_query_1row", n_rows == 1, {"rows": n_rows})
    step("N02c_check", check_row(F.NM["a"]) == "checked", {"name": F.NM["a"]})
    tab_btn("批量审核通过")
    pg.wait_for_timeout(800)
    cb = confirm_box("确认全部审核通过？")
    pg.wait_for_timeout(1200)
    msg = last_msg()
    got = {
        "ac01": pg1(f"SELECT aac002||'/'||aac003||'/'||coalesce(aac004,'N')||'/'||"
                    f"coalesce(to_char(aac006,'yyyy-mm-dd'),'N') FROM ac01 WHERE aac001={F.AC01['w4a']}"),
        "tc90": pg1(f"SELECT aac002||'/'||aac003||'/'||coalesce(aac004,'N')||'/'||"
                    f"coalesce(to_char(aac006,'yyyy-mm-dd'),'N') FROM tc90 WHERE atc900={F.TC90['w4a']}"),
        "list": pg1(f"SELECT aac002||'/'||aac003||'/'||coalesce(aac004,'N')||'/'||"
                    f"coalesce(to_char(aac006,'yyyy-mm-dd'),'N') FROM tc90_list WHERE ikey={F.LIST['w4a']}"),
        "tc93": pg1(f"SELECT aac002||'/'||aac003 FROM tc93 WHERE atc930={F.TC93['w4a']}"),
        "tb91": pg1(f"SELECT atb912||'/'||bae011||'/'||bae017||'/'||bae022||'/'||"
                    f"to_char(bae036,'yyyy-mm-dd') FROM tb91 WHERE atb910={F.TB91['w4a']}"),
    }
    want4 = f"{AAC002_NEW}/{F.NM['a2']}/1/1960-06-01"
    ok = (cb.get("match") is True and msg == "审核保存成功！"
          and got["ac01"] == want4 and got["tc90"] == want4 and got["list"] == want4
          and got["tc93"] == f"{AAC002_NEW}/{F.NM['a2']}"
          and got["tb91"].startswith("3/"))
    step("N02d_pass_25_sync", ok, dict(cb=cb, msg=msg, got=got, want4=want4, err=errs[:2]))
    out["round_values"]["w4a_bae"] = got["tb91"]

    # ══ N03 W4C '23' tab1 终止桶 UI(P3: TC90 翻'5'+LIST 17 列回填+TB91 盖章 aae013=NULL) ══
    fill_input("姓名", F.NM["c"]); tab_btn("查询"); pg.wait_for_timeout(1500)
    check_row(F.NM["c"]); pg.wait_for_timeout(400)
    tab_btn("批量审核通过")
    pg.wait_for_timeout(800)
    cb3 = confirm_box("所选信息包含终止审核，是否继续？")
    pg.wait_for_timeout(1200)
    msg3 = last_msg()
    got3 = {
        "tc90r": pg1(f"SELECT atb90r FROM tc90 WHERE atc900={F.TC90['w4c']}"),
        "list": pg1(f"SELECT aae100||'/'||atb90r||'/'||aaa202||'/'||atc90k||'/'||"
                    f"coalesce(to_char(atc90au,'yyyy-mm-dd'),'N')||'/'||atc90as||'/'||bae011||'/'||"
                    f"to_char(bae036,'yyyy-mm-dd') "
                    f"FROM tc90_list WHERE ikey={F.LIST['w4c']}"),
        "tb91": pg1(f"SELECT atb912||'/'||coalesce(aae013,'N')||'/'||bae011 FROM tb91 "
                    f"WHERE atb910={F.TB91['w4c']}"),
    }
    want_list = f"0/5/{F.REFILL['aaa202']}/{F.REFILL['atc90k']}/2026-06-01/{F.REFILL['atc90as']}/sb4w4/2026-11-01"
    ok3 = (cb3.get("match") is True and msg3 == "审核保存成功！" and got3["tc90r"] == "5"
           and got3["list"].startswith(want_list) and got3["tb91"].startswith("3/N/"))
    step("N03_pass_term_bucket", ok3, dict(cb=cb3, msg=msg3, got=got3, err=errs[:2]))
    out["round_values"]["w4c_list"] = got3["list"]

    # ══ N04 W4B '21' tab1 批量不通过 UI(P2: TB91 '4'+aae013+bae 六件·业务表不动) ══
    fill_input("姓名", F.NM["b"]); tab_btn("查询"); pg.wait_for_timeout(1500)
    fill_input("审核不通过原因", F.NPMSG); pg.wait_for_timeout(300)
    check_row(F.NM["b"]); pg.wait_for_timeout(400)
    tab_btn("批量审核不通过")
    pg.wait_for_timeout(800)
    cb4 = confirm_box("确认全部审核不通过？")
    pg.wait_for_timeout(1200)
    msg4 = last_msg()
    got4 = {
        "tb91": pg1(f"SELECT atb912||'/'||aae013||'/'||bae011||'/'||coalesce(bae017,'N')||'/'||"
                    f"coalesce(bae022,'N') FROM tb91 WHERE atb910={F.TB91['w4b']}"),
        "tc90r": pg1(f"SELECT atb90r FROM tc90 WHERE atc900={F.TC90['w4b']}"),
    }
    ok4 = (cb4.get("match") is True and msg4 == "审核不通过保存成功！"
           and got4["tb91"].startswith(f"4/{F.NPMSG}/") and got4["tc90r"] == "1")
    step("N04_no_pass", ok4, dict(cb=cb4, msg=msg4, got=got4, err=errs[:2]))
    out["round_values"]["w4b_tb91"] = got4["tb91"]

    # ══ N05 W4D tab1 错误数据删除 UI(P4 六表物理 DELETE·仅单选) ══
    fill_input("姓名", F.NM["d"]); tab_btn("查询"); pg.wait_for_timeout(1500)
    check_row(F.NM["d"]); pg.wait_for_timeout(400)
    tab_btn("错误数据删除")
    pg.wait_for_timeout(800)
    cb5 = confirm_box("确认删除错误数据？")
    pg.wait_for_timeout(1200)
    msg5 = last_msg()
    gone = {
        "tc90": pg1(f"SELECT count(*) FROM tc90 WHERE atc900={F.TC90['w4d']}"),
        "list": pg1(f"SELECT count(*) FROM tc90_list WHERE ikey={F.LIST['w4d']}"),
        "tc93": pg1(f"SELECT count(*) FROM tc93 WHERE atc930={F.TC93['w4d']}"),
        "tc08": pg1(f"SELECT count(*) FROM tc08 WHERE atc080={F.TC08['w4d']}"),
        "aa97": pg1(f"SELECT count(*) FROM aa97 WHERE aaa970={F.AA97['w4d']}"),
        "yy": pg1(f"SELECT count(*) FROM tc90_yy WHERE tc90yyid={F.YY['w4d']}"),
        "tb91_kept": pg1(f"SELECT count(*) FROM tb91 WHERE atb910={F.TB91['w4d']}"),
    }
    ok5 = (cb5.get("match") is True and msg5 == "错误数据删除成功！"
           and all(gone[k] == "0" for k in ("tc90", "list", "tc93", "tc08", "aa97", "yy"))
           and gone["tb91_kept"] == "1")
    step("N05_del_error", ok5, dict(cb=cb5, msg=msg5, gone=gone, err=errs[:2]))

    # ══ N06 W4E 报盘导出双键(GET 导出面·kind=jn→户头1/jn1→户头2) ══
    def fetch_export(kind, name):
        r = pg.evaluate(
            """async ([kind, nm]) => {
              const oper = (WB.api && WB.api.store && WB.api.store.oper) || {};
              const u = "/wb/audit-baopan-export?kind=" + kind +
                "&aac003=" + encodeURIComponent(nm) +
                (oper.aae011 ? "&aae011=" + encodeURIComponent(oper.aae011) : "");
              const resp = await fetch(u);
              const cd = resp.headers.get("Content-Disposition") || "";
              const buf = await resp.arrayBuffer();
              const bytes = new Uint8Array(buf.slice(0, 4));
              let h = ""; for (const x of bytes) h += x.toString(16).padStart(2, "0");
              const b64 = btoa(String.fromCharCode(...new Uint8Array(buf)));
              return {status: resp.status, cd: cd.slice(0, 80), head: h, size: buf.byteLength, b64: b64};
            }""", [kind, name])
        path = f"{W}/w4_{kind}.xls"
        if r.get("b64"):
            open(path, "wb").write(base64.b64decode(r["b64"]))
        return r, path
    e1, p1 = fetch_export("jn", F.NM["e1"])
    e2, p2 = fetch_export("jn1", F.NM["e2"])
    ok6 = (e1["status"] == 200 and e1["head"] == "d0cf11e0" and "attachment" in e1["cd"]
           and e2["status"] == 200 and e2["head"] == "d0cf11e0" and "attachment" in e2["cd"])
    step("N06_export_two_kinds", ok6, dict(jn={k: e1[k] for k in ("status", "cd", "head", "size")},
                                           jn1={k: e2[k] for k in ("status", "cd", "head", "size")},
                                           files=[p1, p2]))
    out["round_values"]["export_files"] = [p1, p2]
    out["round_values"]["export_cd_raw"] = [e1["cd"], e2["cd"]]

    # ══ N07 W4F '13' tab2 批量通过 UI(P1 '13' 支 4949-4975: TB92→TB90 十字段; 无 confirm) ══
    pg.goto(NEW + "/?tab=audit&sub=tdad", wait_until="load", timeout=45000)
    pg.wait_for_timeout(1200)
    step("N07a_fill", "filled=" + F.UNIT == fill_input("单位名称", F.UNIT), {"label": "单位名称"})
    tab_btn("查询")  # load2: f2.atb912 默认'2' → W4F/W4G2 两行
    pg.wait_for_timeout(1500)
    step("N07b_check_f", check_row(str(F.TB91["w4f"])) == "checked", {"key": F.TB91["w4f"]})
    tab_btn("批量通过")  # batchPass2 无 confirm(audit.js :529-537)
    pg.wait_for_timeout(1200)
    msg7 = last_msg()
    got7 = {
        "tb90": pg1(f"SELECT aab004||'/'||atb90y||'/'||to_char(atb905,'yyyy-mm-dd')||'/'||atb90a||'/'||"
                    f"atb90b||'/'||atb90z||'/'||atb90aa||'/'||atb90ab||'/'||"
                    f"to_char(atb906,'yyyy-mm-dd')||'/'||to_char(atb907,'yyyy-mm-dd')||'/'||atb90r "
                    f"FROM tb90 WHERE atb900={F.TB90['w4f']}"),
        "tb91": pg1(f"SELECT atb912||'/'||bae011||'/'||coalesce(bae017,'N')||'/'||"
                    f"coalesce(bae022,'N') FROM tb91 WHERE atb910={F.TB91['w4f']}"),
    }
    want90 = (f"{F.TB92_NEW['aab004_']}/{F.TB92_NEW['atb90y_']}/2026-12-01/"
              f"{float(F.TB92_NEW['atb90a_']):.2f}/{float(F.TB92_NEW['atb90b_']):.2f}/"
              f"{float(F.TB92_NEW['atb90z_']):.2f}/aa2/12/2027-12-01/2028-11-30/3")
    ok7 = msg7 == "协议批量审核完成" and got7["tb90"] == want90 and got7["tb91"].startswith("3/")
    step("N07_pass_tdad_batch", ok7, dict(msg=msg7, tb90=got7["tb90"], tb91=got7["tb91"],
                                          want=want90, err=errs[:2]))
    out["round_values"]["w4f_tb90"] = got7["tb90"]

    # ══ N08 W4G2 '11' tab2 弹窗 UI(saveDlg2 audit 节→TB90 '3'+'1'+TB91 盖章) ══
    row8 = pg.evaluate(
        """(k) => { const rows = [...document.querySelectorAll('.el-table__body tr.el-table__row')]
             .filter(r => r.offsetParent !== null);
             const hit = rows.find(r => r.textContent.includes(k));
             if (!hit) return 'no-row';
             const btn = [...hit.querySelectorAll('button')].find(b => b.textContent.includes('单笔审核'));
             if (!btn) return 'no-btn';
             btn.click(); return 'clicked'; }""", str(F.TB91["w4g2"]))
    pg.wait_for_timeout(1500)
    dlg8 = pg.evaluate(
        """(() => { const d = [...document.querySelectorAll('.el-dialog')].find(x => x.offsetParent !== null);
             return d ? d.querySelector('.el-dialog__title').textContent.trim() : 'no-dialog'; })()""")
    # 审核结果默认'3'(openDlg2 dlgForm.atb912='3')·意见空 → 保存(按钮文本=保存(xinqsh doSave))
    pg.locator(".el-dialog:visible button", has_text="保存").first.click()
    pg.wait_for_timeout(1200)
    msg8 = last_msg()
    got8 = {
        "tb90": pg1(f"SELECT atb90r||'/'||coalesce(aae100,'N') FROM tb90 WHERE atb900={F.TB90['w4g2']}"),
        "tb91": pg1(f"SELECT atb912||'/'||bae011||'/'||coalesce(bae017,'N')||'/'||"
                    f"coalesce(bae022,'N') FROM tb91 WHERE atb910={F.TB91['w4g2']}"),
    }
    ok8 = (row8 == "clicked" and "新签协议审核" in dlg8 and msg8 == "已保存"
           and got8["tb90"] == "3/1" and got8["tb91"].startswith("3/"))
    step("N08_dlg_xinqsh_11", ok8, dict(row=row8, dlg=dlg8, msg=msg8, got=got8, err=errs[:2]))
    out["round_values"]["w4g2_bae"] = got8["tb91"]

    # ══ N09 W4B2 '12' tab3 回炉 UI(f3 默认'4'→处理→再次提交 confirm→两请求回炉) ══
    pg.goto(NEW + "/?tab=audit&sub=tdae", wait_until="load", timeout=45000)
    pg.wait_for_timeout(2000)
    tab_btn("查询")  # load3 默认 f3.atb912='4'(onMounted 不跑 load3)
    pg.wait_for_timeout(1500)
    row9 = pg.evaluate(
        """(k) => { const rows = [...document.querySelectorAll('.el-table__body tr.el-table__row')]
             .filter(r => r.offsetParent !== null);
             const hit = rows.find(r => r.textContent.includes(k));
             if (!hit) return 'no-row';
             const btn = [...hit.querySelectorAll('button')].find(b => b.textContent.trim() === '处理');
             if (!btn) return 'no-btn';
             if (btn.disabled) return 'disabled';
             btn.click(); return 'clicked'; }""", str(F.TB91["w4b2"]))
    pg.wait_for_timeout(1500)
    pg.locator(".el-dialog:visible button", has_text="再次提交").first.click()
    pg.wait_for_timeout(800)
    cb9 = confirm_box("是否确认再次提交续签信息进行审核。")
    pg.wait_for_timeout(1200)
    msg9 = last_msg()
    today = pg.evaluate(
        "new Date(Date.now() - new Date().getTimezoneOffset()*60000).toISOString().slice(0,10)")
    got9 = {
        "tb90": pg1(f"SELECT atb90r FROM tb90 WHERE atb900={F.TB90['w4g2b']}"),
        "tb91": pg1(f"SELECT atb912||'/'||aae013 FROM tb91 WHERE atb910={F.TB91['w4b2']}"),
    }
    ok9 = (row9 == "clicked" and cb9.get("match") is True and msg9 == "处理完成！"
           and got9["tb90"] == "2" and got9["tb91"] == f"2/于{today}再次提交")
    step("N09_tdae_resubmit", ok9, dict(row=row9, cb=cb9, msg=msg9, got=got9, today=today,
                                        err=errs[:2]))

    # ══ N10 非写形态(tab3 '3' 行处理键 disabled·旧 doChangeButton onAfterSelect 等价面) ══
    # f3.atb912 下拉切 '3'(限定可见 pane 内——三页签同名 label 防串)
    sel10 = pg.evaluate(
        """(() => { const items = [...document.querySelectorAll('.el-form-item')]
             .filter(x => x.offsetParent !== null);
             const it = items.find(x => x.querySelector('label') &&
               x.querySelector('label').textContent.trim() === '审核标志');
             if (!it) return 'no-item';
             it.querySelector('.el-select').click(); return 'opened'; })()""")
    pg.wait_for_timeout(600)
    pg.locator(".el-select-dropdown:visible .el-select-dropdown__item",
               has_text="3 审核通过").first.click()
    pg.wait_for_timeout(400)
    # 存量 '3' 行多页占满首页(诊断实证)——加单位名称过滤收敛夹具行
    fill_input("单位名称", F.UNIT)
    tab_btn("查询")
    pg.wait_for_timeout(1500)
    dis = pg.evaluate(
        """(k) => { const rows = [...document.querySelectorAll('.el-table__body tr.el-table__row')]
             .filter(r => r.offsetParent !== null);
             const hit = rows.find(r => r.textContent.includes(k));
             if (!hit) return 'no-row';
             const btn = [...hit.querySelectorAll('button')].find(b => b.textContent.trim() === '处理');
             return btn ? (btn.disabled ? 'disabled' : 'enabled') : 'no-btn'; }""",
        str(F.TB91["w4g2"]))
    step("N10_grey_state", sel10 == "opened" and dis == "disabled",
         {"sel": sel10, "w4g2_handle": dis,
          "note": "atb912='3' 行处理键 disabled(旧 tdae_cont.js:20-30 等价面)"})

    # ══ N11 W4G mxjs passJs×2 API 层(UI 链依赖 doZhongzhi para 门·两侧 API 等价面) ══
    caps.clear()
    r11 = pg.evaluate(
        """async () => {
          const a = await WB.api.proc("PKG_RCPQ_FZ.PRC_PASS_JS", {atc900: "90014005", atc9t4: "3"});
          const b = await WB.api.proc("PKG_RCPQ_FZ.PRC_PASS_JS", {atc900: "90014006", atc9t4: "4"});
          return {a: {appCode: a.appCode, errMsg: a.errMsg || null},
                  b: {appCode: b.appCode, errMsg: b.errMsg || null}};
        }""")
    got11 = {
        "g3": pg1("SELECT string_agg(atc9t4, ',') FROM ac10 WHERE atc900=90014005"),
        "g4": pg1("SELECT string_agg(atc9t4, ',') FROM ac10 WHERE atc900=90014006"),
    }
    # 第 19 跑勘正(与旧侧 O11 同源): string_agg('') 无分隔符拼接两行'3','3'='33' 是拼接假象
    # ——真实逐行值='3'/'4'(旧包体 :1886 SET=PRM_ATC9T4 纯赋值·新译文 TdFzCases.kt:53 同),
    # 改带分隔符口径两侧同形可比
    ok11 = (r11["a"]["appCode"] == 1 and r11["b"]["appCode"] == 1
            and got11["g3"] == "3,3" and got11["g4"] == "4,4")
    step("N11_pass_js_two_states", ok11, dict(resp=r11, got=got11, err=errs[:2]))

    # ══ N12 W4A1 '24' API 层(P1 '24' 支 5240-5248: AB01→TC90 三字段+尾链盖章) ══
    r12 = pg.evaluate(
        """async () => {
          const p = Object.assign({atb910: "90013009", atb912: "3"}, WB.api.operAae());
          return await WB.api.proc("PKG_RCPQ.PRC_COMFIRM_SH", p);
        }""")
    pg.wait_for_timeout(1200)
    got12 = {
        "tc90": pg1(f"SELECT atb90r||'/'||coalesce(aab001_1::text,'N')||'/'||coalesce(id_1::text,'N')||'/'||"
                    f"coalesce(aab004_1,'N') FROM tc90 WHERE atc900={F.TC90['w4a1']}"),
        "tb91": pg1(f"SELECT atb912||'/'||bae011||'/'||coalesce(bae017,'N')||'/'||"
                    f"coalesce(bae022,'N') FROM tb91 WHERE atb910={F.TB91['w4a1']}"),
        "log": pg1(f"SELECT count(*) FROM wb_audit_log WHERE action LIKE '%COMFIRM_SH%' "
                   f"AND aae036 >= now() - interval '10 minutes'"),
    }
    ok12 = (r12["appCode"] == 1 and got12["tc90"] == "3/90011001/99011001/对拍W4调转单位"
            and got12["tb91"].startswith("3/") and int(got12["log"]) >= 1)
    step("N12_proc_24_branch", ok12, dict(resp={k: r12.get(k) for k in ("appCode", "errMsg")},
                                          got=got12, err=errs[:2]))
    out["round_values"]["w4a1_bae"] = got12["tb91"]

    # ══ N13 审计留痕面+终态登记(aae036 时间窗) ══
    logn = pg1(f"SELECT count(*) FROM wb_audit_log WHERE aae036 >= now() - interval '15 minutes' "
               f"AND (action LIKE 'proc:%' OR action LIKE 'wb:%export%')")
    out["final"] = {
        "w4a_bae": out["round_values"].get("w4a_bae"),
        "w4c_list": out["round_values"].get("w4c_list"),
        "w4f_tb90": out["round_values"].get("w4f_tb90"),
        "export_files": out["round_values"].get("export_files"),
        "audit_log_recent": logn,
        "proc_caps": caps[:8],
    }
    json.dump(out, open(W + "/w4_new_side.json", "w"), ensure_ascii=False, indent=1)
    step("N13_final_registered", int(logn) >= 6, {"audit_log_recent": logn,
         "note": "wb_audit_log 留痕面(proc:/wb: 前缀·铁律 8)"})
    pg.screenshot(path=W + "/w4_new_final.png")
    b.close()

print("PROBE-W4-NEW DONE")
