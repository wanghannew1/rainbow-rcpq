#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单575 账号种子生成器: sys_org_user_unit 43 账号 → wb_auth_user INSERT(含 PBKDF2 口令哈希)。

口令形(候否决点 A 申报形): PBKDF2WithHmacSHA256·120000 迭代·16B 随机盐/账号·32B 派生键,
存储串 'pbkdf2$120000$<saltB64>$<hashB64>'(与 rcpq-web PasswordHash.kt 校验端同规约·
跨语言标准算法规约互洽)。初始口令=随机 12 位小写无歧义字母数字, 统一值, 仅 stdout 一次性
打印(凭据纪律: 明文不落任何文件/回执/提交物; 运行时经直报渠道送达指导方转用户)。

红线: 只读 PG SELECT; 输出仅 SQL 文件(work/ddcp575/seed_accounts_575.sql)与一次性口令。
"""
import base64
import hashlib
import secrets
import subprocess
from pathlib import Path

REPO = Path("/home/ubuntu/github/rainbow-rcpq")
OUT = REPO / "work/ddcp575/seed_accounts_575.sql"
ITER = 120000


def sqlstr(s):
    return "'" + s.replace("'", "''") + "'"


def pg(sql):
    out = subprocess.run(
        ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", sql],
        capture_output=True, text=True, check=True,
        env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin:/usr/local/bin"})
    return [ln.split("|") for ln in out.stdout.splitlines() if ln.strip()]


def main():
    rows = pg("SELECT account, aae011, COALESCE(aae019,'') FROM sys_org_user_unit ORDER BY account")
    assert len(rows) == 43, f"账号宇宙 {len(rows)} != 43"
    alphabet = "abcdefghjkmnpqrstuvwxyz23456789"  # 无 0/o/1/l/i 歧义字符
    pw = "".join(secrets.choice(alphabet) for _ in range(12))
    lines = [
        "-- 单575 账号种子(43 全量·不重不漏) — 由 scripts/ddcp575/seed_accounts_575.py 生成。",
        "-- 口令形(候否决点 A 申报形): PBKDF2WithHmacSHA256/120000 迭代/16B 随机盐/账号,",
        "--   存储串 pbkdf2$120000$<saltB64>$<hashB64>(与 rcpq-web PasswordHash.kt 同规约)。",
        "--   初始口令=统一随机值(一次性渠道送达, 明文零落盘零入库零提交)。",
        "--   旧侧 .60 UP_ORG_USER.PASSWORD 63 账号全同 24 字符值(_probe_575 §3 实拍)不复刻",
        "--   (旧形形态运行态未证·acegi 0.8.3 缺省明文仅静态证据——不复刻即不引入未知明文)。",
        "-- 幂等: ON CONFLICT (account) DO UPDATE password_hash(重跑=统一换新口令)。",
        "",
        "INSERT INTO wb_auth_user (account, aae011, aae019, password_hash, enabled) VALUES",
    ]
    vals = []
    for acct, aae011, aae019 in rows:
        salt = secrets.token_bytes(16)
        h = hashlib.pbkdf2_hmac("sha256", pw.encode("utf-8"), salt, ITER, dklen=32)
        stored = f"pbkdf2${ITER}${base64.b64encode(salt).decode()}${base64.b64encode(h).decode()}"
        vals.append(f"  ({sqlstr(acct)}, {sqlstr(aae011)}, {sqlstr(aae019)}, '{stored}', '1')")
    lines.append(",\n".join(vals))
    lines.append("  ON CONFLICT (account) DO UPDATE SET password_hash = EXCLUDED.password_hash,")
    lines.append("    aae011 = EXCLUDED.aae011, aae019 = EXCLUDED.aae019, enabled = '1';")
    lines.append("")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"OK: {OUT} rows={len(vals)}")
    print("INITIAL_PASSWORD_ONCE(勿记录入档): " + pw)


if __name__ == "__main__":
    main()
