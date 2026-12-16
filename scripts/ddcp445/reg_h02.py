#!/usr/bin/env python3
"""reg_h02.py — 单445 批1 回归 H02：PRC_序列 白名单封堵 SQL 注入（probe_h02.py 适配·断言翻向版）
源件: debug/rainbow-rcpq/work/probe_h02.py (fb 定谳件·8081+rainbow_rcpq_fb·a062fac)
本件: BASE/PG 环境可切(REG_BASE/REG_SSH)·默认 local 8080+rainbow_rcpq·jar 625df851(批1 修复态)
修法(TdbpImportCases.kt 序列()): 成分白名单 ^\\d*$ (aaa030/aae002/aaa110前4)+lx∈{A,D}+
  可绑参点绑参(nextval CAST regclass·to_regclass)·CREATE SEQUENCE 标识符靠白名单·catch→null 保留·
  白名单拒单 warn 日志(服务层首个 Slf4j logger·fail-loud 审计 389 恒行②)。
翻向(§7.3): R1/R2 牺牲表**存活**+怪名序列不产生（注入根除）·响应静默面同构保留(seq=null)；
  新增 R3 白名单分量拒单(lx='B' 枚举外/aaa030 夹注入串)·R4 30 门保留(28 位 aaa030 全数字 35>30)·
  R0 加同参重调二号递增(§7.3-2)。
  R1c(fix r2): aaa110 注入尾 "2026;--" 被 take(4) 截断=**安全发号 '120262A0001'**(中性化非拒单·
  同等安全——白名单只验前 4 位, 尾串丢弃不进标识符)。
S9: DROP 副作用序列/牺牲表·seq_% 总数回基线。注入载荷仍指自建牺牲表, 绝不打业务表。"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

BASE = os.environ.get("REG_BASE", "http://localhost:8080")
SSH70 = os.environ.get("REG_SSH") == "1"
PROC = "/proc/PKG_派遣批量导入.PRC_序列"
RUN = sys.argv[1] if len(sys.argv) > 1 else "ddcp445-r1"
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print(("✅ " if ok else "❌ ") + name + (" — " + detail if detail else ""))


def sql(q):
    if SSH70:   # 405 课恒行: ssh 远端 SQL 单 argv + shlex.quote
        argv = ["ssh", "-o", "BatchMode=yes", "vodserver@172.16.0.70",
                "PGPASSWORD=rcpq_dev psql -h 127.0.0.1 -U rcpq -d rainbow_rcpq -tAc " + shlex.quote(q)]
    else:
        argv = ["psql", "postgresql://rcpq:rcpq_dev@localhost:5432/rainbow_rcpq", "-tAc", q]
    r = subprocess.run(argv, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        print("SQL-ERR:", q[:160], (r.stderr or "").splitlines()[:1])
    return (r.stdout or "").strip()


def seq_post(body):
    url = BASE + urllib.parse.quote(PROC)
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None


def seq_count():
    return int(sql("SELECT count(1) FROM pg_sequences WHERE schemaname='public' AND sequencename LIKE 'seq_%'"))


def tbl(name):
    return sql(f"SELECT to_regclass('{name}') IS NOT NULL")


# ── S0 ─────────────────────────────────────────────
cleanup_first = sql('DROP SEQUENCE IF EXISTS "seq_1a);" ; DROP SEQUENCE IF EXISTS seq_1a ; '
                    "DROP SEQUENCE IF EXISTS seq_9a_9 ; DROP SEQUENCE IF EXISTS seq_12026a_2 ; "
                    "DROP TABLE IF EXISTS h02v ; DROP TABLE IF EXISTS h02v2")
base_seqs = seq_count()
reg = seq_post({})[1]  # 空体→缺参-1 亦证端点活着且直透请求体
rec("S0 端点在册·缺参守卫直透（空体→appCode=-1 缺少 aaa030）",
    isinstance(reg, dict) and reg.get("appCode") == -1 and "aaa030" in str(reg.get("errMsg")),
    f"响应={reg} · 基线 seq_% 序列数={base_seqs}")

# ── R0 正向对照（合法四参建号·绑参重构后行为不变）─────────────────
st0, r0 = seq_post({"aaa030": "9", "aae002": "9", "aaa110": "", "lx": "A"})
rec("R0-1 合法四参 appCode=1 且返参=900009A0001（白名单放行·nextval 绑参取号）",
    st0 == 200 and r0.get("appCode") == 1 and r0.get("seq") == "900009A0001", f"响应={r0}")
rec("R0-2 序列 seq_9a_9 已创建", sql("SELECT count(1) FROM pg_sequences WHERE sequencename='seq_9a_9'") == "1")
st0b, r0b = seq_post({"aaa030": "9", "aae002": "9", "aaa110": "", "lx": "A"})
rec("R0-3 §7.3-2 同参重调二号递增=900009A0002", st0b == 200 and r0b.get("seq") == "900009A0002", f"响应={r0b}")

# ── R1 主判别（牺牲表 h02v）——翻向: 注入根除·牺牲表存活 ────────────
sql("CREATE TABLE h02v (id int)")
sql("INSERT INTO h02v VALUES (42)")
rec("R1-0 牺牲表 h02v 就位", tbl("h02v") == "t")
PAYLOAD1 = 'a";drop table h02v;--'           # 21 字符 → 全名 seq_1a";drop table h02v;--_2 = 28 ≤ 30
st1, r1 = seq_post({"aaa030": "1", "aae002": "2", "aaa110": "", "lx": PAYLOAD1})
print(f"  R1 POST→HTTP {st1} {json.dumps(r1, ensure_ascii=False)}")
rec("R1-1 静默面保留: 白名单拒单走既有 catch→null 同形 {appCode:1, seq:null}（与旧端失败归宿同构）",
    st1 == 200 and r1.get("appCode") == 1 and r1.get("seq") is None, f"响应={r1}")
rec("R1-2 翻向主判: 牺牲表 h02v **存活**（to_regclass≠NULL）→ 多语句注入根除", tbl("h02v") == "t")
rec("R1-3 翻向: 怪名序列 seq_1a **未产生**（stmt1 断串面消失）",
    sql("SELECT count(1) FROM pg_sequences WHERE sequencename='seq_1a'") == "0")

# ── R1b 白名单分量拒单（新增·逐分量）───────────────────────────────
for tag, body in (
    ("lx 枚举外 'B'（旧规格注释 B=减少·运行时实文 D——枚举外拒）",
     {"aaa030": "1", "aae002": "2", "aaa110": "", "lx": "B"}),
    ("aaa030 夹注入串 '1;drop table h02v--'",
     {"aaa030": "1;drop table h02v--", "aae002": "2", "aaa110": "", "lx": "A"}),
    ("aae002 夹引号 \"2'x\"",
     {"aaa030": "1", "aae002": "2'x", "aaa110": "", "lx": "D"}),
):
    stb, rb = seq_post(body)
    rec(f"R1b {tag} → seq=null 拒单", stb == 200 and rb is not None and rb.get("seq") is None,
        f"响应={rb}")
rec("R1b 汇总: h02v 仍存活", tbl("h02v") == "t")

# ── R1c aaa110 take(4) 截断语义（fix r2·中性化非拒单）─────────────────
# 白名单只验 aaa110.take(4)="2026"(数字通过)→注入尾 ";--" 被 take(4) 丢弃=安全发号
# (同等安全非拒单——fb r1 实测 seq='120262A0001', 序列 seq_12026a_2)
stc, rc_ = seq_post({"aaa030": "1", "aae002": "2", "aaa110": "2026;--", "lx": "A"})
rec("R1c aaa110 注入尾被 take(4) 截断 → 安全发号 '120262A0001'(中性化非拒单·同等安全)",
    stc == 200 and rc_ is not None and rc_.get("seq") == "120262A0001", f"响应={rc_}")
rec("R1c 序列名 seq_12026a_2 就位(take(4) 后成分构造·注入尾不进标识符)",
    sql("SELECT count(1) FROM pg_sequences WHERE sequencename='seq_12026a_2'") == "1")
rec("R1c h02v 仍存活", tbl("h02v") == "t")

# ── R2 30 门保留对照（新增·全数字 35>30）──────────────────────────
st2, r2 = seq_post({"aaa030": "9" * 28, "aae002": "9", "aaa110": "", "lx": "A"})
rec("R2 30 门保留: 全数字成分 name 35>30 → seq=null（白名单不替门）",
    st2 == 200 and r2.get("seq") is None, f"响应={r2}")

# ── S9 ─────────────────────────────────────────────
sql('DROP SEQUENCE IF EXISTS "seq_1a);"')
sql("DROP SEQUENCE IF EXISTS seq_1a")
sql("DROP SEQUENCE IF EXISTS seq_9a_9")
sql("DROP SEQUENCE IF EXISTS seq_12026a_2")
sql("DROP TABLE IF EXISTS h02v")
sql("DROP TABLE IF EXISTS h02v2")
post_seqs = seq_count()
rec("S9 清场: seq_% 序列数回基线·牺牲表全清·业务表零接触",
    post_seqs == base_seqs and tbl("h02v") == "f" and tbl("h02v2") == "f",
    f"基线={base_seqs} 终态={post_seqs}")

print(f"\n══ reg_h02 {RUN} @ {BASE}: {len(PASS)} 过 / {len(FAIL)} 挂 ══")
if FAIL:
    print("挂:", "; ".join(FAIL))
sys.exit(1 if FAIL else 0)
