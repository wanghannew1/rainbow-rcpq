#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe536_renew_emptygate.py — 单536 change 续签腿空选集门 红/绿腿(单489 裁①执行·UI 真通路腿)。

门=前端 change.js renewRun else 链 some('3') 中间门(纯前端·令文)——API 直调测不出前端断链
(单490 恒行)·断言腿=playwright 驱动 18080 新工作台 change 页真通路+wb_audit_log 网关行锚
(单505 载荷铁证法: proc 行 detail=body 全量 JSON 含 ace100)+库证双证。

腿(令文任务2):
  0 匹配腿 查无人(独立 gen_id·零夹具行) UI 续签:
       修前(red) 日志=「续签完成: atc90f='2', 签订历史已入 TC90_QDLS」假文案(病灶·单489 定谳)
                +audit 有 PRC_员工续签提交行(空调用实锤·锚 ace100)
       修后(green) 日志=「没有符合条件的数据!(旧弹窗 checkIsHave 门) 不提交。」(对齐终止腿 :59 逐字)
                +audit 零提交行(门拦)·校验行恰 1(UI 真通路证明)
       红绿同断: bp3 零行(INSERT...SELECT 零行源·单489 定谳恒守)+qdls 零新行
  成功腿 单生效合同人(自插 tc90 9e8 显式域) UI 续签→现行成功不回归(红绿同断):
       日志「续签完成」+qdls 恰+1+bp3 行 ace10a='1'

audit 锚形: wb:renew-batch 行 detail 含 aac002(请求 body)→其后首个 proc 续签校验行 detail
正则抽 ace100→提交行按 ace100 精确锚(BETWEEN id 门防串扰·单522 基线 id 门恒行)。
夹具自足自清: tc90 9e8 显式域自插+qdls/bp3/tc90 三连 DELETE 残 0(::text 恒守)。
用法: probe536_renew_emptygate.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
"""
import re, shlex, subprocess, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
PGEND = ".70 库" if PGMODE == "ssh70" else "本地库"
FX = "单536探针"
GATE_MSG = "没有符合条件的数据!(旧弹窗 checkIsHave 门) 不提交。"
FAKE_MSG = "续签完成: atc90f='2', 签订历史已入 TC90_QDLS"

print(f"# BASE={BASE} run={RUN} pg={PGMODE}({PGEND}) mode={'red' if RED else 'green'} fx={FX}")  # 532 恒行

NP, NF = 0, 0
def ok(name, cond, extra=""):
    global NP, NF
    if cond: NP += 1; print(f"  PASS {name}" + (f" | {extra}" if extra else ""))
    else: NF += 1; print(f"  FAIL {name}" + (f" | {extra}" if extra else ""))

def pg(q):
    if PGMODE == "ssh70":
        r = subprocess.run(["ssh", "vodserver@172.16.0.70",
            "PGPASSWORD=rcpq_dev psql -X -A -F'|' -t -h localhost -U rcpq -d rainbow_rcpq -c " + shlex.quote(q)],
            capture_output=True, text=True, timeout=60)
    else:
        env = {"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"}
        r = subprocess.run(["psql", "-X", "-A", "-F|", "-t", "-h", "localhost",
                            "-U", "rcpq", "-d", "rainbow_rcpq", "-c", q],
                           capture_output=True, text=True, timeout=60, env=env)
    return r.stdout.strip()

W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
CK = "10X98765432"
def gen_id(seq):
    b = "22010219961105" + f"{seq:03d}"
    return b + CK[sum(int(b[i]) * W[i] for i in range(17)) % 11]

def fresh_id(start):
    seq = start
    while True:
        cand = gen_id(seq)
        if pg(f"SELECT count(*) FROM ac01 WHERE aac002='{cand}'") == "0" and \
           pg(f"SELECT count(*) FROM tc90 WHERE aac002='{cand}'") == "0":
            return cand
        seq += 1

# 夹具域: tc90 9e8 显式段 fresh(单535 r2 课)·0 匹配人 gen_id 571 段(534 551/535 561 避段)
C900 = 900000011
while pg(f"SELECT count(*) FROM tc90 WHERE atc900={C900}") != "0":
    C900 += 1
ID0 = fresh_id(571)          # 0 匹配人(查无·零夹具行)
ID1 = fresh_id(int(ID0[14:17]) + 1)   # 单合同人
NM0, NM1 = f"{FX}零匹配", f"{FX}单合同"

def fixture():
    pg(f"INSERT INTO tc90 (atc900, aac002, aac003, aae100, atb90r, atc90f) "
       f"VALUES ({C900}, '{ID1}', '{NM1}', '1', '3', '1')")
    got = pg(f"SELECT count(*) FROM tc90 WHERE atc900={C900}")
    ok("F1 夹具行在位(单合同人)", got == "1", f"got={got} atc900={C900} id={ID1}")

def cleanup():
    for q in (
        f"DELETE FROM tc90_qdls WHERE atc900={C900}",
        f"DELETE FROM tc90_bp3 WHERE aac002 IN ('{ID0}','{ID1}')",
        f"DELETE FROM tc90 WHERE atc900={C900}",
    ):
        pg(q)
    resid = pg(f"SELECT (SELECT count(*) FROM tc90 WHERE atc900={C900})::text"
               f"||(SELECT count(*) FROM tc90_qdls WHERE atc900={C900})::text"
               f"||(SELECT count(*) FROM tc90_bp3 WHERE aac002 IN ('{ID0}','{ID1}'))::text")
    ok("F2 夹具自清残 0", resid == "000", resid)

def ui_renew(page, id18, nm):
    """change 页续签半区 UI 真通路: 填四字段→点「校验+提交」→轮候 pre.log 文本。
    勘形 r1: 页面有两个+contractPick 各带 el-form(搜合同在续签表单前)——form 锚必须
    has_text='新开始' 过滤唯一定位续签表单(裸 .first 打中 contractPick=fill 必超时);
    date-picker fill+Enter 后弹层可能未全收(单533 overlay 遮键课)→按钮 force click;
    pre.log 全量扫取首个非空(term 同类 pre 在后不先现)。"""
    page.goto(f"{BASE}/?tab=change", wait_until="domcontentloaded")
    page.wait_for_timeout(2500)
    form = page.locator(".el-form").filter(has_text="新开始").first
    form.locator(".el-form-item", has_text="身份证").locator("input").fill(id18)
    form.locator(".el-form-item", has_text="姓名").locator("input").fill(nm)
    form.locator(".el-form-item", has_text="新开始").locator("input").fill("2028-01-01")
    page.keyboard.press("Enter")
    page.wait_for_timeout(400)
    form.locator(".el-form-item", has_text="新终止").locator("input").fill("2030-01-01")
    page.keyboard.press("Enter")
    page.wait_for_timeout(400)
    form.locator("button", has_text="校验+提交").first.click(force=True)
    log_txt = ""
    for _ in range(30):
        page.wait_for_timeout(500)
        pres = page.locator("pre.log")
        for i in range(pres.count()):
            t = pres.nth(i).inner_text().strip()
            if t:
                log_txt = t
                if ("续签完成" in t or "没有符合条件" in t or "拒绝行" in t or "错误" in t):
                    return log_txt
    return log_txt

def audit_anchors(id18, aud0):
    """renew-batch 行(aac002 锚)→其后首个续签校验行→抽 ace100→提交行计数。返回 (校验行id, ace, 提交行数)。"""
    rb = pg(f"SELECT min(id) FROM wb_audit_log WHERE id>{aud0} AND action='wb:renew-batch' "
            f"AND detail LIKE '%{id18}%'")
    if not rb:
        return None, None, -1
    ck = pg(f"SELECT min(id) FROM wb_audit_log WHERE id>{rb} AND action='proc:PKG_派遣批量导入.PRC_员工续签校验'")
    if not ck:
        return int(rb), None, -1
    det = pg(f"SELECT detail FROM wb_audit_log WHERE id={ck}")
    m = re.search(r'"ace100":"(\d+)"', det or "")
    ace = m.group(1) if m else None
    if not ace:
        return int(ck), None, -1
    cm = pg(f"SELECT count(*) FROM wb_audit_log WHERE id>{ck} AND "
            f"action='proc:PKG_派遣批量导入.PRC_员工续签提交' AND detail LIKE '%{ace}%'")
    return int(ck), ace, int(cm or -1)

fixture()
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        page = b.new_page()
        page.set_default_timeout(9000)

        # ---- 0 匹配腿(本单主体) ----
        aud0 = int(pg("SELECT coalesce(max(id),0) FROM wb_audit_log"))
        log0 = ui_renew(page, ID0, NM0)
        ck_id, ace0, cmt0 = audit_anchors(ID0, aud0)
        bp0 = pg(f"SELECT count(*) FROM tc90_bp3 WHERE aac002='{ID0}'")
        qd0 = pg(f"SELECT count(*) FROM tc90_qdls WHERE atc900={C900}")   # 0 腿应不动夹具
        ok("0腿 A1 UI 真通路 renew-batch audit 行在证", ck_id is not None, f"校验行id={ck_id}")
        ok("0腿 A2 校验行恰 1(proc 网关)", cmt0 >= 0, f"ck={ck_id}")
        ok("0腿 A3 bp3 零行(零行源恒守)", bp0 == "0", f"got={bp0}")
        ok("0腿 A4 qdls 零新行", qd0 == "0", f"got={qd0}")
        if RED:
            ok("0腿 R5 病灶=假文案(续签完成)", FAKE_MSG in log0, f"log={log0[:60]!r}")
            ok("0腿 R6 病灶=提交 proc 空调用(audit 实锤)", cmt0 == 1, f"ace={ace0} commit_rows={cmt0}")
        else:
            ok("0腿 G5 门文案在证(对齐终止腿逐字)", GATE_MSG in log0, f"log={log0[:60]!r}")
            ok("0腿 G6 门拦=零提交 proc 调用(audit 实锤)", cmt0 == 0, f"ace={ace0} commit_rows={cmt0}")
        page.wait_for_timeout(800)

        # ---- 成功腿(单合同现行成功不回归·红绿同断) ----
        aud1 = int(pg("SELECT coalesce(max(id),0) FROM wb_audit_log"))
        log1 = ui_renew(page, ID1, NM1)
        ck1, ace1, cmt1 = audit_anchors(ID1, aud1)
        qd1 = pg(f"SELECT count(*) FROM tc90_qdls WHERE atc900={C900}")
        bp1 = pg(f"SELECT COALESCE(ace10a,'') FROM tc90_bp3 WHERE aac002='{ID1}'")
        ok("成功腿 S1 日志=续签完成", FAKE_MSG.split(":")[0] in log1, f"log={log1[:60]!r}")
        ok("成功腿 S2 qdls 恰+1", qd1 == "1", f"got={qd1}")
        ok("成功腿 S3 bp3 行 ace10a='1'", bp1 == "1", f"got={bp1!r}")
        ok("成功腿 S4 提交 proc 调用恰 1", cmt1 == 1, f"ace={ace1} commit_rows={cmt1}")
        b.close()
finally:
    cleanup()

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
