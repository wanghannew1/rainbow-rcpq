#!/usr/bin/env python3
"""指导单 180 两步配置 headless 实证(367 尾段勘正版): Kotlin LS (serena 预种 261.13587.0) 在
rainbow-rcpq 上跑 180 批固定动作三原语——符号解析(find_symbol)+引用面(request_referencing_symbols)
+诊断(request_text_document_diagnostics)。与 serena MCP REPL 同一 solidlsp 代码路径。

⭐367 尾段勘正(指导方工具口径四项照准件④「headless_check 修复+一次真实 LS 使用作验收腿」):
  [缺陷定谳] 原版 VERDICT 公式 ok=bool(found) and real_err==0——把 LS classpath 残噪当失败信号,
  与本文件 docstring 自书「本脚本=证据采集器非验收门——硬证据=引用面输出+gradlew compileKotlin 绿门」
  自相矛盾(180 批实跑即 VERDICT: CHECK 之病灶)。
  [修复] 判定公式改为三真门: VERDICT=PASS ⇔ ①符号解析命中 ∧ ②引用面返回 ∧ ③gradlew
  compileKotlin rc==0(JAVA_HOME=java-21·:rcpq-web:compileKotlin 全面真编译)。LS 诊断面降回
  证据位(噪声计数+残差存证打印·不拦判定)。
  [真实 LS 验收腿] 新增 leg2=CC-1 改动面 TdRosterCases.kt roster(TdRosterCases.kt:24 col8·
  本批 @Transactional 收口四处之首)——三原语打在真改动文件上=「一次真实 LS 使用」兑现。
  [LS 261 工具局限净发现(367 首跑实证)] request_referencing_symbols 对 @Transactional 注解 fun
  (roster)崩: LSPError "Error while resolving FirNamedFunctionImpl"=LS 内部 FIR 解析错非脚本错
  → 引用面原语 try/except 降级为证据申报(TOOL-LIMIT 行), 兜底门=TdSettleCalc.kt:55 调用点
  request_definition 跨文件回解析(0-based 54,24·sed 实文锚)须命中 TdRosterCases.kt。
  [引用面门口径] 「执行无崩」非「非空」——doXuqsh 首跑返回 0 引用如实记录(空≠假败);
  [solidlsp API 实证净发现] ReferenceInSymbol.dataclass 字段=symbol(dict)+line+character 平铺
  (非 .location); Location TypedDict 键=relativePath(camelCase)——180 批原版 relative_path 键名
  错误且 refs 非空遍历路径从未实证过, 本版一并修正。
用法: /home/ubuntu/.local/share/uv/tools/serena-agent/bin/python scripts/serena_headless_check.py
  (护栏: LS/gradle 双 JVM=内存重户·ulimit 豁免(playwright 同款课)·timeout+time -v+tee+PIPESTATUS 全带)
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, "/home/ubuntu/.local/share/uv/tools/serena-agent/lib/python3.13/site-packages")

REPO = "/home/ubuntu/github/rainbow-rcpq"
# leg1: 180 批原锚(doXuqsh 定义行 468 → 0-based 467; 列=方法名起始)
REL1 = "rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdbdStateMachineCases.kt"
LINE1, COL1 = 467, 8
# leg2: 367 CC-1 改动面(roster 定义行 24 → 0-based 23; 列=方法名起始 col 8)
REL2 = "rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdRosterCases.kt"
LINE2, COL2 = 23, 8
# leg2 兜底锚: TdSettleCalc.kt:55 调用点 rosterCases.roster( — roster 起始 0-based col 24(sed 实证)
CALC_REL = "rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdSettleCalc.kt"
CALC_LINE, CALC_COL = 54, 24

def compile_gate():
    env = dict(os.environ, JAVA_HOME="/usr/lib/jvm/java-21-openjdk-amd64")
    r = subprocess.run(["./gradlew", ":rcpq-web:compileKotlin", "--console=plain", "-q"],
                       cwd=REPO, env=env, capture_output=True, text=True, timeout=540)
    return r.returncode, (r.stderr or "")[-500:]

def ls_leg(ls, rel, line, col, symname, def_anchor=None):
    # ① 符号解析
    tree = ls.request_full_symbol_tree(within_relative_path=rel)
    found = []

    def walk(nodes):
        for n in nodes:
            if n.get("name") == symname:
                found.append((n.get("name"), n.get("kind")))
            walk(n.get("children", []) or [])

    walk(tree)
    print("SYMBOL_RESOLVE [%s %s]:" % (rel.rsplit('/', 1)[-1], symname),
          found if found else "NOT FOUND (tree heads: %s)" % [n.get("name") for n in tree[:6]])
    # ② 引用面 (180 批固定动作 a)——LS 261 对 @Transactional 注解 fun 引用面崩
    #    (FirNamedFunctionImpl resolve 错=工具口径台账净发现)→ try/except 降级为证据申报,
    #    脚本不死于 LS 内部错; def_anchor 提供时追加调用点 request_definition 回解析
    #    (跨文件定义真门: TdSettleCalc.kt:55 调用点光标 → 须回中 TdRosterCases.kt roster 定义)
    refs_ok = True
    ref_sigs = []
    ref_note = ""
    try:
        refs = ls.request_referencing_symbols(rel, line, col, include_imports=True)
        for r in refs:
            s = r.symbol or {}
            loc = s.get("location") or {}
            ref_sigs.append((s.get("name"), loc.get("relativePath") or loc.get("relative_path"),
                             (loc.get("range") or {}).get("start", {}).get("line")))
        print("REFERENCING_SYMBOLS [%s] (%d):" % (symname, len(refs)), ref_sigs)
    except Exception as e:
        refs_ok = False
        ref_note = "%s: %s" % (type(e).__name__, str(e)[:180])
        print("REFERENCING_SYMBOLS [%s] LS-TOOL-LIMIT(降级证据位): %s" % (symname, ref_note))
    def_ok = None
    if def_anchor:
        drel, dline, dcol, dfile = def_anchor
        try:
            defs = ls.request_definition(drel, dline, dcol)
            hits = [d.get("relativePath") for d in defs]
            def_ok = any(h and h.endswith(dfile) for h in hits)
            print("DEFINITION_AT_CALLER [%s ← %s:%d:%d]: %s → %s"
                  % (symname, drel.rsplit('/', 1)[-1], dline + 1, dcol + 1, hits,
                     "HIT(跨文件定义解析真门)" if def_ok else "MISS"))
        except Exception as e:
            def_ok = False
            print("DEFINITION_AT_CALLER LS-TOOL-LIMIT(降级证据位): %s: %s"
                  % (type(e).__name__, str(e)[:180]))
    # 引用面门=「执行无崩」口径: 0 引用=如实记录非假败; 崩则由 def_anchor 跨文件定义门兜底
    leg_refs_ok = refs_ok or bool(def_ok)
    # ③ 诊断 (180 批固定动作 b·证据位)
    NOISE = re.compile(
        r"Cannot access .*java\.|Unresolved (reference|name: ?(java|IllegalArgumentException))"
        r"|module classpath|supertype of"
        r"|Cannot infer type (for|of) type parameter"
        r"|Inapplicable candidate"
        r"|is ambiguous"
        r"|actual type is 'java\.lang\.Exception'"
        r"|Too many arguments for"
        r"|Redeclaration")
    diags = ls.request_text_document_diagnostics(rel)
    errs = [d for d in diags if (d.get("severity") or 1) <= 2]
    noise = [d for d in errs if NOISE.search(d.get("message") or "")]
    real = [d for d in errs if d not in noise]
    print("DIAGNOSTICS [%s] total=%d errs=%d classpath_noise=%d residual=%d (证据位·不拦判定)"
          % (symname, len(diags), len(errs), len(noise), len(real)))
    for d in real[:8]:
        print("  RESIDUAL", d.get("severity"), d.get("range", {}).get("start", {}).get("line"),
              (d.get("message") or "")[:120])
    return bool(found), leg_refs_ok, ref_note

def main():
    from solidlsp.ls import SolidLanguageServer
    from solidlsp.ls_config import LanguageServerConfig, LanguageServerId
    from solidlsp.settings import SolidLSPSettings

    # serena MCP server 的 solidlsp_dir=~/.serena (预种 LS 在其 language_servers/static 下);
    # 不传则默认 ~/.solidlsp, 会触发重新下载并被 CDN allowlist 拒
    settings = SolidLSPSettings(solidlsp_dir="/home/ubuntu/.serena")
    config = LanguageServerConfig(ls_id=LanguageServerId.KOTLIN, workspace_folders=["."], is_project_trusted=True)
    ls = SolidLanguageServer.create(config, REPO, timeout=600, solidlsp_settings=settings)
    ls.start()
    try:
        ok1_a, ok1_b, note1 = ls_leg(ls, REL1, LINE1, COL1, "doXuqsh")
        # leg2 引用面崩时兜底锚=TdSettleCalc.kt:55 调用点(0-based 54,24·sed 实证)
        # rosterCases.roster( → 跨文件定义回解析须命中 TdRosterCases.kt
        ok2_a, ok2_b, note2 = ls_leg(ls, REL2, LINE2, COL2, "roster",
                                     def_anchor=(CALC_REL, CALC_LINE, CALC_COL, "TdRosterCases.kt"))
    finally:
        ls.stop()
    # ④ 真编译门(判定三门之三·原版缺位即 CHECK 病灶)
    rc, tail = compile_gate()
    print("COMPILE_GATE :rcpq-web:compileKotlin rc=%d%s" % (rc, (" tail: " + tail.replace("\n", " | ")[:300]) if rc else ""))
    ok = ok1_a and ok1_b and ok2_a and ok2_b and rc == 0
    print("VERDICT:", "PASS" if ok else "FAIL",
          "(符号解析 leg1=%s leg2=%s·引用面 leg1=%s leg2=%s·编译门=%s)"
          % (ok1_a, ok2_a, ok1_b, ok2_b, rc == 0))
    for n in (note1, note2):
        if n:
            print("LS261 TOOL-LIMIT 申报:", n)
    sys.exit(0 if ok else 2)

if __name__ == "__main__":
    main()
