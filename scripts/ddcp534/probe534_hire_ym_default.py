#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""probe534_hire_ym_default.py — 单534 hire 参保年月默认值兜底 红/绿腿(f9 裁定六三态断言·API 全链)。

三态(f9 裁定六·独立人员造腿勿复用污染证物态):
  态① 不填 aaa603/aaa503 + aae002=下月 + aaa407='1' →
       修前(red) aaa601=null 且 aaa501=null(病灶·单533「新通路 null」运行态在证)
       修后(green) aaa601=aae002 值(aae002 直拷·旧联动形 tdba_cont.js :1612-1621 复刻)
                  + aaa501=AA95 异动日法动态期望(nDd>17→次月 yyyyMM 否则当月·:464 先例 verbatim)
  态② aaa407='0' → aaa501=null(不参保门·旧 js :775-786 else null 同构)·aaa601 仍兜底=aae002
  态③ 手填 aaa603=aaa503=下月合法域 → 兜底不覆写手填(保单478 录入域铁证)

造腿值域=probe478 绿腿正本借形(r1 教训: aae002=当月触「费用时限」拦+aae011 须 sys_org_user_unit
真行 '001'+atc90r 缺省 null——三嫌疑全勘·校验 proc 批级 appCode=1 遮行级拒=单489 空转同族·
全链腿必带 ace10b/ace10a 行级诊断)。

全链: POST /wb/hire-batch → PRC_员工导入校验 → PRC_员工导入提交 → tc90 库证(提交腿落列)。
夹具自足自清: gen_id 合法身份证(GB11643·独立三号)·ac01/tc90/tc90_list/tb91/tc90_bp 全显式键收·残 0 硬断言。
库证引锚注端: PGMODE=local 引锚=本地库 / PGMODE=ssh70 引锚=.70 库(回执必注)。
aa95 定点 220100000000 在役 aaa951=17(双端亲拍·单479 定点形)——期望动态算+实测时点注记入输出。
用法: probe534_hire_ym_default.py [BASE] [RUN] [PGMODE local|ssh70] [--red]
跑法(shell 侧勿加 timeout 包裹): python3 -u scripts/ddcp534/probe534_hire_ym_default.py \
  http://localhost:18080 red2 local --red 2>&1 | tee work/ddcp534/probe534_red_local_r2.log
"""
import datetime, json, shlex, subprocess, sys
import requests

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:18080"
RUN = sys.argv[2] if len(sys.argv) > 2 else "run1"
PGMODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "local"
RED = "--red" in sys.argv
PGEND = ".70 库" if PGMODE == "ssh70" else "本地库"
FX_TAG = "单534探针"

print(f"# BASE={BASE} run={RUN} pg={PGMODE}({PGEND}) mode={'red' if RED else 'green'} fx={FX_TAG}")  # 532 恒行: 首行解析回显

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

# AA95 异动日期望动态算(同式 nDd>aaa951→次月 else 当月·aaa951=17 双端在役亲拍)
AAA951 = 17
today = datetime.date.today()
ndd = today.day
cur_ym = today.strftime("%Y%m")
next_ym = (today.replace(day=28) + datetime.timedelta(days=4)).replace(day=1).strftime("%Y%m")
exp_501 = next_ym if ndd - AAA951 > 0 else cur_ym
print(f"# 时点注记: nDd={ndd} aaa951={AAA951} → {'次月' if ndd - AAA951 > 0 else '当月'}分支·期望 aaa501={exp_501}(裁定六时点注记·跨月跑不炸恒红防线)")

# 合法身份证生成(e2e_business.py gen_id 同算法·GB11643)
W = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
CK = "10X98765432"
def gen_id(seq):
    b = "22010219961105" + f"{seq:03d}"
    s = sum(int(b[i]) * W[i] for i in range(17))
    return b + CK[s % 11]

def fresh_id(start):
    """从 start 起找 ac01/tc90 双库皆无的号(重跑防撞)。"""
    seq = start
    while True:
        cand = gen_id(seq)
        if pg(f"SELECT count(*) FROM ac01 WHERE aac002='{cand}'") == "0" and \
           pg(f"SELECT count(*) FROM tc90 WHERE aac002='{cand}'") == "0":
            return cand
        seq += 1

AAE011 = "001"  # sys_org_user_unit 真行(probe478 正本: 校验/提交 user 查询须命中)
AAE002 = next_ym  # 费用年月=下月(probe478 红/绿腿在证域: 当月触「费用时限」拦·下月过)
FX603 = next_ym   # 态③ 手填值用合法域(下月·断言兜底不覆写手填=保478·过去月域未验证不冒险)
# 态①② 造腿 aae00p='7-岗位外包'(r2 运行态定谳: 单478 必拦门=参保 && aae00p∈(1,5)·'7'∉(1,5)
# →aaa603/aaa503 可空过校验·且 ∉(2,3,4,6) 提交腿 :739-741 强制归零不开→aaa407='1' 保持=
# AA95 兜底判中·UI 真实可达操作序列=岗位外包人员参保默认年月·恰本单修补场景)·态③='1-派遣'(手填过必拦)
AE1 = "7-岗位外包"
AE3 = "1-派遣"

# 过校验+过提交腿值域（probe478 绿腿正本借形+e2e 正本真值域合流——r3/diag3 定谳:
# atb930/900/aab001=0 过校验但提交腿 :930 ab01 查询 null→「查询单位信息出错」行拒·
# probe478 绿腿「提交 proc 零触」从未验证提交腿=0 值域提交死·必真值 37312/58332/151 e2e 在册域）
def hire_body(id18, name, aaa407, aaa603=None, aaa503=None, aae00p=AE1):
    b = {
        "aac002": id18, "aac003": name, "aae00p": aae00p,
        "atb930": 37312, "atb900": 58332, "aab001": 151,
        "atc90a": "1-固定期限", "atc90c": "2026-12-01", "atc90d": "2027-12-01",
        "atc905": "3000", "aae005": "13800138000",
        "atc90ax": "2030-12-31", "atc90b": "2026-12-01",
        "atb90a": "0", "atb90b": "0",
        "aaa402": "1", "aaa407": aaa407,
        "aaa110": "220100000000", "aaa120": "220100000000",
        "aaa302": "3000", "aaa303": "3000", "atb90s": "12:12",
        "aae002": AAE002,
        "aae011": AAE011,
    }
    if aaa603 is not None: b["aaa603"] = aaa603
    if aaa503 is not None: b["aaa503"] = aaa503
    return b

def full_chain(body, id18, tag):
    """hire-batch→校验→提交·返回 (ok, ace, detail)。行级诊断: ace10b 拒因+ace10a 态回显。"""
    try:
        resp = requests.post(BASE + "/wb/hire-batch", json=body, timeout=120)
    except Exception as e:
        return False, None, f"hire-batch 异常 {e}"
    if resp.status_code != 200:
        return False, None, f"hire-batch HTTP {resp.status_code} {resp.text[:120]}"
    ace = resp.json().get("ace100")
    if ace is None:
        return False, None, f"ace100 空 {resp.text[:120]}"
    bp = pg(f"SELECT COALESCE(aaa603,''),COALESCE(aaa503,''),aaa407,aae002 FROM tc90_bp WHERE ace100={ace}")
    ok(f"{tag} B1 批次行落(aaa603/aaa503/aaa407/aae002)", bool(bp), f"bp={bp!r}")
    r = requests.post(BASE + "/proc/PKG_派遣批量导入.PRC_员工导入校验",
                      json={"ace100": str(ace), "aae011": AAE011}, timeout=120).json()
    vmsg = str(r.get("errMsg") or "") + "|" + pg(f"SELECT coalesce(ace10b,'') FROM tc90_bp WHERE ace100={ace}")
    if r.get("appCode") != 1 or "不能为空" in vmsg or "不符合要求" in vmsg and "0】条数据不符合要求" not in vmsg:
        return False, ace, f"校验拒 appCode={r.get('appCode')} msg={vmsg[:220]}"
    r = requests.post(BASE + "/proc/PKG_派遣批量导入.PRC_员工导入提交",
                      json={"ace100": str(ace), "aae011": AAE011}, timeout=120).json()
    a10a = pg(f"SELECT ace10a FROM tc90_bp WHERE ace100={ace}")
    if r.get("appCode") != 1:
        return False, ace, f"提交拒 appCode={r.get('appCode')} msg={str(r.get('errMsg'))[:160]}"
    if a10a != "1":
        return False, ace, f"提交后 ace10a={a10a!r}(≠1 完成态·行级空转嫌疑)"
    return True, ace, ""

def cleanup(id18):
    for q in (
        f"DELETE FROM tb91 WHERE atb91z IN (SELECT atc900 FROM tc90 WHERE aac002='{id18}')",
        f"DELETE FROM tc90_list WHERE atc900 IN (SELECT atc900 FROM tc90 WHERE aac002='{id18}')",
        f"DELETE FROM tc90 WHERE aac002='{id18}'",
        f"DELETE FROM ac01 WHERE aac002='{id18}'",
        f"DELETE FROM tc90_bp WHERE aac002='{id18}'",
    ):
        pg(q)

def residual(id18):
    # ::text 恒守(r4 课: bigint||bigint 无运算符=pg() 吞 stderr 假 FAIL·C3 断言失真)
    return pg(f"SELECT (SELECT count(*) FROM ac01 WHERE aac002='{id18}')::text"
              f"||(SELECT count(*) FROM tc90 WHERE aac002='{id18}')::text"
              f"||(SELECT count(*) FROM tc90_bp WHERE aac002='{id18}')::text")

CASES = [
    # (标签, aae00p, aaa407, aaa603, aaa503, 修前期望(a601,a501), 修后期望(a601,a501))
    ("态①", AE1, "1", None, None, (None, None), (AAE002, exp_501)),
    ("态②", AE1, "0", None, None, (None, None), (AAE002, None)),
    ("态③", AE3, "1", FX603, FX603, (FX603, FX603), (FX603, FX603)),
]

seq_base = 551
for tag, aep, a407, a603, a503, exp_red, exp_green in CASES:
    id18 = fresh_id(seq_base)
    seq_base = int(id18[14:17]) + 1
    name = f"{FX_TAG}{tag}"
    print(f"-- {tag} id={id18} aae00p={aep} aaa407={a407} aaa603={a603} aaa503={a503}")
    chain_ok, ace, detail = full_chain(hire_body(id18, name, a407, a603, a503, aep), id18, tag)
    ok(f"{tag} C0 全链(hire-batch→校验→提交)", chain_ok, detail)
    exp = exp_red if RED else exp_green
    e601, e501 = exp
    got = pg(f"SELECT COALESCE(aaa601::text,'null')||'/'||COALESCE(aaa501::text,'null') "
             f"FROM tc90 WHERE aac002='{id18}'") if chain_ok else ""
    g601, _, g501 = got.partition("/")
    ok(f"{tag} C1 tc90.aaa601={e601 or 'null'}", got != "" and g601 == (e601 or "null"),
       f"got={g601!r} exp={e601!r} 库证端={PGEND}")
    ok(f"{tag} C2 tc90.aaa501={e501 or 'null'}", got != "" and g501 == (e501 or "null"),
       f"got={g501!r} exp={e501!r} 库证端={PGEND}")
    cleanup(id18)
    ok(f"{tag} C3 夹具自清残 0", residual(id18) == "000", residual(id18))

print(f"== SUMMARY PASS={NP} FAIL={NF} ==")
sys.exit(0 if NF == 0 else 1)
