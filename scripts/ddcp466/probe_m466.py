#!/usr/bin/env python3
"""probe_m466.py — M09 emplq bc 弹窗年龄框 computed 形修复判别（单466·观察席预拟判别值 F1/F2/F3）
病灶(debug M09·中·确定): emplq.js 修前 `function jbxAge(){}` 普通函数被模板 `:model-value="jbxAge"`
传引用→el-input String(fn) 源码串上屏。修(档 §7.1 computed 形): :8 解构补 computed+:456
function→computed(函数体 verbatim·空/非法日期 "—" 分支保持·模板/setup 返回零改动)。
判别腿:
  F1 年龄框=年龄数字或 "—"(缺陷态=含 "function jbxAge" 源码串)
  F2 响应性+正确性: 双员工开弹窗, 各读 出生日期(disabled input)→python 同式算期望年龄→
     逐员工 displayed==expected(computed 依赖 st.jbx.form.aac006=每次重开重算·换人即换算)
  F3 提交面零 age 入载荷: ①保存(未动 form)→jbxDirty 门静默不发(304 恒行·零写断言:
     交互 POST 零发出) ②served 静态=age 分支 :model-value+v-model 循环 fd[0]!=='age'+
     全文件无 st.jbx.form.age 写点(payload 构造=Object.assign({},d.form) 故 form 无 age
     键→载荷不可能含 age·AC01 无 age 实体列=服务行亦无)
  F4 served 静态: "const jbxAge = computed" 在案+模板 :model-value="jbxAge" 形保持
零库写: 不动 form 不点保存修改面·jbxOpen 只 GET·保存腿走未修改静默门。
跑法: python3 scripts/ddcp466/probe_m466.py [BASE] [RUN]
  （playwright 恒行: 无 -I·无 ulimit·BASE 在前 argv·行圈定 #pane-bc=ui409w4 同工艺）"""
import re, sys, time
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "m466-r1"
PASS, FAIL = [], []


def chk(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


def expect_age(aac006: str):
    """与 emplq.js computed 同式: new Date(b.slice(0,10) 转 /) → floor((now-epoch)/31557600000)"""
    s = str(aac006)[:10].replace("-", "/")
    try:
        t = time.strptime(s, "%Y/%m/%d")
    except ValueError:
        return None
    import calendar
    epoch_ms = int(calendar.timegm((t.tm_year, t.tm_mon, t.tm_mday, 0, 0, 0, 0, 0, 0)) - time.timezone) * 1000
    return str((int(time.time() * 1000) - epoch_ms) // 31557600000)


with sync_playwright() as p:
    br = p.chromium.launch()
    pg = br.new_page()
    posts = []
    pg.on("request", lambda r: posts.append((r.method, r.url, r.post_data or ""))
          if r.method == "POST" and ("interaction" in r.url or "/proc/" in r.url) else None)
    ctx = pg.context

    # F4 served 静态（先行·零 UI 依赖）
    r = ctx.request.get(f"{BASE}/js/pages/emplq.js", timeout=15000)
    src = r.text() if r.ok else ""
    chk("F4-1 served: const jbxAge = computed 在案", "const jbxAge = computed" in src, f"len={len(src)}")
    chk("F4-2 served: 模板 :model-value=\"jbxAge\" 形保持", ':model-value="jbxAge"' in src)
    chk("F4-3 served: v-model 循环排除 age(fd[0] !== 'age')", "fd[0] !== 'age'" in src)
    age_writes = [ln for ln in src.splitlines()
                  if re.search(r"form\.age\b|form\[['\"]age['\"]\]", ln)]
    chk("F4-4 served: 全文件零 st.jbx.form.age 写点", not age_writes, str(age_writes[:2]))

    # bc 页签直达(ui409w4 同 URL 形)→行圈定 #pane-bc(el-tabs 隐藏 pane 仍渲染·圈定防串页签)
    pg.goto(f"{BASE}/?tab=emplq&sub=bc", wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(1200)
    pbc = pg.locator("#pane-bc")

    def open_dialog(row_idx: int):
        pbc.locator("tbody tr").nth(row_idx).click()
        pg.wait_for_timeout(400)
        pbc.get_by_role("button", name="基本信息变更(不审核)").first.click()
        pg.wait_for_timeout(900)
        return pg.locator(".el-dialog", has_text="身份证号码、姓名除外").first

    def read_field(dlg, label: str):
        return dlg.locator(f".el-form-item:has(label:has-text('{label}')) input").first.input_value()

    # F1: 首员工年龄框形态+只读面(档案 §7.3 回归4)
    dlg = open_dialog(0)
    v1 = read_field(dlg, "年龄")
    chk("F1 年龄框=数字或—(非函数源码串)", v1 == "—" or re.fullmatch(r"\d+", v1) is not None,
        f"v={v1[:40]}")
    chk("F1-补 年龄框仍 disabled(§7.3 回归4 只读面)",
        dlg.locator(".el-form-item:has(label:has-text('年龄')) input").first.is_disabled())

    # F2: 双员工 computed 正确性+响应性(每次重开=依 aac006 重算)
    b1 = read_field(dlg, "出生日期")
    e1 = expect_age(b1)
    ok1 = e1 is not None and v1 == e1
    chk("F2-1 员工A displayed==expected(computed 同式)", ok1, f"出生={b1} v={v1} exp={e1}")
    # 关闭→换行(隔 4 行取异出生日概率高; 行数<5 兜底末行·同行巧合由 F2-3 容忍)→重开
    dlg.locator("button", has_text="关闭").first.click()
    pg.wait_for_timeout(400)
    n_rows = pbc.locator("tbody tr").count()
    dlg = open_dialog(4 if n_rows > 4 else max(0, n_rows - 1))
    v2 = read_field(dlg, "年龄")
    b2 = read_field(dlg, "出生日期")
    e2 = expect_age(b2)
    ok2 = e2 is not None and v2 == e2
    chk("F2-2 员工B displayed==expected(重开重算)", ok2, f"出生={b2} v={v2} exp={e2}")
    chk("F2-3 双员工出生不同则年龄随算(响应性旁证)",
        b1 == b2 or v1 != v2, f"b1={b1} b2={b2} v1={v1} v2={v2}")
    if b1 == b2:
        print("  注: 两行出生日期相同(巧合)·响应性以 F2-1/F2-2 逐开逐算成立为准")

    # F3-1: 未动 form 点保存→静默不发(交互 POST 零发出·零写)
    n0 = len(posts)
    dlg.locator("button", has_text="保存").first.click()
    pg.wait_for_timeout(1500)
    chk("F3-1 未修改保存→jbxDirty 门静默不发(交互 POST 零发出)", len(posts) == n0,
        f"posts={len(posts)-n0}")
    chk("F3-2 零写旁证: 探针全程无写请求", len(posts) == 0,
        "; ".join(f"{m} {u[:60]}" for m, u, _ in posts[:3]))
    br.close()

print(f"\n══ {RUN} 总结: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
