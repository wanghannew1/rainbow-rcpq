#!/usr/bin/env python3
"""指导单 180 两步配置 headless 实证: Kotlin LS (serena 预种 261.13587.0) 在 rainbow-rcpq 上
跑 180 批固定动作原语——符号解析(find_symbol)+改前引用面(request_referencing_symbols)
+改后诊断(request_text_document_diagnostics)。与 serena MCP REPL 同一 solidlsp 代码路径。
用法: uv-venv-python scripts/serena_headless_check.py (退出码 0=全过)
"""
import sys

sys.path.insert(0, "/home/ubuntu/.local/share/uv/tools/serena-agent/lib/python3.13/site-packages")

from solidlsp.ls import SolidLanguageServer
from solidlsp.ls_config import LanguageServerConfig, LanguageServerId
from solidlsp.settings import SolidLSPSettings

REPO = "/home/ubuntu/github/rainbow-rcpq"
REL = "rcpq-service/src/main/kotlin/com/jlrc/rcpq/service/td/TdbdStateMachineCases.kt"
# doXuqsh 定义行 468 (1-based) → 0-based 467; 列=方法名起始
LINE, COL = 467, 8

def main():
    # serena MCP server 的 solidlsp_dir=~/.serena (预种 LS 在其 language_servers/static 下);
    # 不传则默认 ~/.solidlsp, 会触发重新下载并被 CDN allowlist 拒
    settings = SolidLSPSettings(solidlsp_dir="/home/ubuntu/.serena")
    config = LanguageServerConfig(ls_id=LanguageServerId.KOTLIN, workspace_folders=["."], is_project_trusted=True)
    ls = SolidLanguageServer.create(config, REPO, timeout=600, solidlsp_settings=settings)
    ls.start()
    try:
        # ① 符号解析
        tree = ls.request_full_symbol_tree(within_relative_path=REL)
        found = []

        def walk(nodes):
            for n in nodes:
                if n.get("name") == "doXuqsh":
                    found.append((n.get("name"), n.get("kind")))
                walk(n.get("children", []) or [])

        walk(tree)
        print("SYMBOL_RESOLVE:", found if found else "NOT FOUND (tree heads: %s)" % [n.get("name") for n in tree[:6]])

        # ② 改前引用面 (180 批固定动作 a) — ReferenceInSymbol(symbol, line, character)
        refs = ls.request_referencing_symbols(REL, LINE, COL, include_imports=True)
        ref_sigs = []
        for r in refs:
            s = r.symbol or {}
            loc = s.get("location") or {}
            ref_sigs.append((s.get("name"), loc.get("relative_path"), (loc.get("range") or {}).get("start", {}).get("line")))
        print("REFERENCING_SYMBOLS (%d):" % len(refs), ref_sigs)

        # ③ 改后诊断 (180 批固定动作 b) — kotlin-lsp 261 无 Gradle 工程模型导入时
        #    JDK 类全部解析不了 (Cannot access java.*/Unresolved java.*), 系 classpath 噪声;
        #    真编译门=gradlew compileKotlin, 此处只识别噪声外的新增错误
        import re
        NOISE = re.compile(r"Cannot access .*java\.|Unresolved (reference|name: ?(java|IllegalArgumentException))|module classpath|supertype of")
        diags = ls.request_text_document_diagnostics(REL)
        errs = [d for d in diags if (d.get("severity") or 1) <= 2]  # Error=1 Warning=2
        noise = [d for d in errs if NOISE.search(d.get("message") or "")]
        real = [d for d in errs if d not in noise]
        print("DIAGNOSTICS total=%d errs=%d classpath_noise=%d real=%d" % (len(diags), len(errs), len(noise), len(real)))
        for d in real[:8]:
            print("  REAL", d.get("severity"), d.get("range", {}).get("start", {}).get("line"), (d.get("message") or "")[:120])

        ok = bool(found) and len(real) == 0
        print("VERDICT:", "PASS" if ok else "CHECK")
        sys.exit(0 if ok else 2)
    finally:
        ls.stop()

if __name__ == "__main__":
    main()
