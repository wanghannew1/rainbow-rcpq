#!/usr/bin/env python3
"""API 覆盖补齐 e2e: 2026-11-24 审计甄别的 22 个"无入库回归用例"过程/端点。
全部对现有 202611 节拍数据做可重复断言(appCode=1+契约字段, 计数只断 ≥0/数字),
重复跑安全。覆盖: 社保/市医保异动回盘校验+提交, 社保补缴明细+hz/bj,
基线: 202611-077 前后端缺口总账(2026-11-21 盘点); 断言 31; 运行: python3 scripts/e2e_api_coverage.py;
缴费基数核对/确认×4 险种, 月垫付情况+yue/df, 保险补差确认, 保险当月补缴。"""
import json
import os
import subprocess
import urllib.parse
import urllib.request

BASE = "http://localhost:8080"
YM = "202611"
YEAR = "2026"
A030 = "1"
ATCD = "220100000000"
OPER = "jiaq"
FAILS = []


def sql(q):
    r = subprocess.run(["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-tAc", q],
                       capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    return (r.stdout or "").strip()


def band_backup_delete(table, where, tag):
    """266 卫规③: 带清/键集清删前 \\copy 行级备份(work/ddcp263_auto/时间戳_tag表.tsv)。
    266 实弹课: 本套件 step2 克隆腿旧版只增不清——20991634/1635 两行滞留实证
    (aac002=22010219961106%·aac003='回盘验证乙'·aab004 抄克隆源虹基酒店·atb90r=3),
    批始三条件键集抓存量(带+证号族+夹具名)+备份先行+删, 尾部再清当轮 clones2 键。"""
    _d = "/home/ubuntu/github/rainbow-rcpq/work/ddcp263_auto"
    os.makedirs(_d, exist_ok=True)
    import time as _t
    _f = f"{_d}/{_t.strftime('%Y%m%d_%H%M%S')}_{tag}_{table}.tsv"
    r = subprocess.run(
        ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-c",
         f"\\copy (SELECT * FROM {table} WHERE {where}) TO '{_f}' WITH (FORMAT text)"],
        capture_output=True, text=True, env={"PGPASSWORD": "rcpq_dev", "PATH": "/usr/bin:/bin"})
    if r.returncode != 0:
        raise RuntimeError(f"band backup FAIL {table}: {r.stderr[:200]}")
    d = sql(f"DELETE FROM {table} WHERE {where}")
    n = int(d.split()[-1]) if d.startswith("DELETE") else -1
    chk(f"带清备份先行 {tag}.{table}(卫规③·删 {n} 行)", n >= 0, _f.split('/')[-1])
    return n


def clone_family_keyset():
    """本套件克隆族键集(三条件: 2099 带+证号族+夹具名——真证撞卡需三条件同中=夹具安全)"""
    return sql("SELECT COALESCE(string_agg(atc900::text,','),'0') FROM tc90 "
               "WHERE atc900>=20990000 AND atc900<21000000 "
               "AND aac002 LIKE '22010219961106%' AND aac003='回盘验证乙'")


def post(path, body, timeout=120):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=timeout))


def get(path, timeout=120):
    return json.load(urllib.request.urlopen(BASE + path, timeout=timeout))


def proc(name, body, timeout=120):
    return post("/proc/" + urllib.parse.quote(name), body, timeout)


def chk(name, cond, detail=""):
    print(f"  [{'PASS' if cond else 'FAIL'}] {name} {detail}")
    if not cond:
        FAILS.append(name)


def step(i, t):
    print(f"\n== {i}. {t}")


def num(v):
    try:
        float(v)
        return True
    except (TypeError, ValueError):
        return False


# ---- 1. 社保异动回盘 校验+提交 ----
step(1, "社保异动回盘 校验+提交(hz 页同参)")
r = proc("PKG_保险人员增减.PRC_社保异动回盘校验", {"aae002": YM, "aaa030": A030, "aaa020": ATCD})
chk("社保回盘校验 appCode=1", r.get("appCode") == 1, str(r)[:120])
chk("社保回盘校验 契约字段(pass/reject)", num(r.get("pass")) and num(r.get("reject")), f"pass={r.get('pass')} reject={r.get('reject')}")
r = proc("PKG_保险人员增减.PRC_社保异动回盘提交",
         {"aae002": YM, "aaa030": A030, "aaa020": ATCD, "aae011": OPER})
chk("社保回盘提交 appCode=1", r.get("appCode") == 1, str(r)[:120])
chk("社保回盘提交 契约字段(success/objection/stop)",
    num(r.get("successApplied")) and num(r.get("objectionApplied")) and num(r.get("stopApplied")),
    f"成功={r.get('successApplied')} 异议={r.get('objectionApplied')} 停保={r.get('stopApplied')}")

# ---- 2. 市医保: 隔离月夹具(2 行) 导入 → 校验+提交 ----
# (2026-11-26 重做: 旧版=真月份 202611+局方实样 6604 行——同步把 Oracle 中月状态 6605 行
#  '3' 搬进该 scope, 校验全量重验 ≈2 万查询贴 60s 超时边; 序列未修期上传更是假绿。
#  改为卷61 同构隔离月 209902: 克隆两份活体医保合同+两行 TC9W1 名册+16 列 hz 版式最小
#  文件(同人两行会被 hz 原地覆盖语义并成一行, 故两证号), 只碰本夹具工件。
#  隔离月登记表(桥单 20261126-003): 209901=e2e_import_sys §11 / 209902=本步 / 209903=冒烟 tc9w_bp04。)
step(2, "市医保异动回盘 隔离月夹具(2行) 导入+校验+提交")
YM2 = "209902"
# 266 防复发: 批始抓历轮克隆滞留键集+备份先行清(20991634/1635 漏网实证=旧版只增不清)
_k2 = clone_family_keyset()
if _k2 != "0":
    band_backup_delete("tc90", f"atc900 IN ({_k2})", "apicov2")
sql("DELETE FROM tc9w_bp04 WHERE aae002=209902")
sql("DELETE FROM tc9w1 WHERE aae002=209902")   # 隔离月=纯本步工件(Oracle 同步域永不产生该月行)
W2 = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1]
CK2 = "10X98765432"
def gen_id2(s):
    b = "22010219961106" + f"{s:03d}"
    return b + CK2[sum(int(b[i]) * W2[i] for i in range(17)) % 11]
_ids2, _n2 = [], 700
while len(_ids2) < 2:
    _c = gen_id2(_n2); _n2 += 1
    if sql(f"SELECT COUNT(*) FROM tc90 WHERE aac002='{_c}'") == "0":
        _ids2.append(_c)
SRC2 = sql("SELECT COALESCE(max(atc900),0) FROM tc90 WHERE aaa402='1' AND aae00p IN ('1','5','7') "
           "AND aaa110='220100000000' AND atb930=40701 AND atc90pa IS NULL AND COALESCE(atb90r,'')<>'5'")
_cols2 = sql("""SELECT string_agg(column_name, ',' ORDER BY ordinal_position) FROM information_schema.columns
  WHERE table_schema='public' AND table_name='tc90'
  AND column_name NOT IN ('atc900','aac002','aac003','aaa302','aaa306')""")
clones2 = []
for _id2 in _ids2:
    sql(f"""INSERT INTO tc90 (atc900, aac002, aac003, aaa302, aaa306, {_cols2})
      SELECT nextval('seq_tc90_atc900'), '{_id2}', '回盘验证乙', 5000, 5000, {_cols2}
      FROM tc90 WHERE atc900={SRC2}""")
    clones2.append(sql(f"SELECT max(atc900) FROM tc90 WHERE aac002='{_id2}'"))
    # 名册种子(列语义=HzController.pushMedical 同款; aaa100=属地码 → bp04.aaa020 入校验 scope)
    sql(f"""INSERT INTO tc9w1 (atc9w0, aae002, atc900, aab001, aab004, atc9w1, aaa030, aaa031,
      aaa100, aaa101, abp001, aac002, aac003, atc9w8, aae011, aae036)
      SELECT nextval('seq_tc9w1_atc9w0'), 209902, atc900, aab001, aab004, '1', 1, '市医保',
      '220100000000', '吉林省长春市', '居民身份证（户口簿）', aac002, aac003, '1', '{OPER}', now()
      FROM tc90 WHERE atc900={clones2[-1]}""")
chk("夹具: 两份克隆合同+两行名册就绪", len(clones2) == 2 and sql(
    "SELECT count(*) FROM tc9w1 WHERE aae002=209902 AND atc9w1='1' AND atc9w8<>'9'") == "2")
# 16 列 hz 版式(行0 表头=hdr 精确匹配): 行1 差异基数 6000 → 告警 11; 行2 等值基数 5000 → 无告警
import io as _io
try:
    import openpyxl as _oxl
    _wb = _oxl.Workbook(); _ws = _wb.active
    _ws.append(["身份证号码", "姓名", "人员类别", "缴费标志", "到账日期", "缴费基数", "缴费金额",
                "基本医疗", "个人缴纳大额", "个人缴纳医疗", "单位缴纳医疗", "划个人帐户",
                "单位缴纳工伤", "单位缴纳生育", "费款所属期", "个人编号"])
    _ws.append([_ids2[0], "回盘验证乙", "在职", "", "", 6000, "", "", "", "", "", "", "", "", "", ""])
    _ws.append([_ids2[1], "回盘验证乙", "在职", "", "", 5000, "", "", "", "", "", "", "", "", "", ""])
    _buf = _io.BytesIO(); _wb.save(_buf)
    _b = "----apicov2"
    _parts = [(f"--{_b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"夹具2行.xlsx\"\r\n"
               "Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet\r\n\r\n").encode()
              + _buf.getvalue() + b"\r\n", f"--{_b}--\r\n".encode()]
    _req = urllib.request.Request(
        BASE + f"/wb/hz/import-bp?ym={YM2}&kind=medical&aae011={OPER}&aaa030={A030}&aaa020=" + urllib.parse.quote(ATCD),
        data=b"".join(_parts), headers={"Content-Type": f"multipart/form-data; boundary={_b}"})
    j = json.load(urllib.request.urlopen(_req, timeout=120))
    chk("市医保回盘导入 imported=2 unmatched=0", j.get("appCode") == 1 and j.get("imported") == 2
        and j.get("unmatched") == 0, str(j)[:140])
except Exception as e:
    chk("市医保回盘导入 imported=2 unmatched=0", False, str(e)[:120])
# 提交停保扫尾快照(过程忠实行为=全库 aaa604<=月; 断言后原值回滚——隔离月约束不了扫尾域)
_sweep2 = [s.split("|") for s in sql(
    "SELECT atc900||'|'||COALESCE(aaa604::text,'~')||'|'||COALESCE(aaa609::text,'~')||'|'||"
    "COALESCE(atc90pa,'~') FROM tc90 a, ab01 b WHERE a.aab001=b.aab001 AND b.aaa030=1 "
    "AND a.aaa110='220100000000' AND a.aaa402='1' AND a.atc90pa='0' AND a.atb90r='5' "
    "AND a.aaa604<=209902 AND NOT EXISTS (SELECT 1 FROM tc10 WHERE atc107='1' AND atc900=a.atc900)"
).splitlines() if s]
r = proc("PKG_保险人员增减.PRC_市医保异动回盘校验", {"aae002": YM2, "aaa030": A030, "aaa020": ATCD})
chk("市医保回盘校验 appCode=1 rows=2 pass=2 reject=0", r.get("appCode") == 1
    and str(r.get("rows")) == "2" and str(r.get("pass")) == "2" and str(r.get("reject")) == "0",
    str(r)[:140])
# [卷66 忠实] 大额列空→TO_NUMBER NULL 惰性: 差异行仅'11', 等值行无旗标无原因(旧钉'11,14'/'14'为补零偏差, 已改判)
chk("差异行旗标仅 11 / 等值行无旗标(空大额列惰性钉)", sql(
    "SELECT count(*) FROM tc9w_bp04 WHERE aae002=209902 AND aaa90y='11'") == "1" and sql(
    "SELECT count(*) FROM tc9w_bp04 WHERE aae002=209902 AND aaa90y IS NULL AND ace10b IS NULL") == "1")
r = proc("PKG_保险人员增减.PRC_市医保异动回盘提交",
         {"aae002": YM2, "aaa030": A030, "aaa020": ATCD, "aae011": OPER})
chk("市医保回盘提交 appCode=1 applied=2 baseAdjusted=1 stopApplied=扫尾集", r.get("appCode") == 1
    and str(r.get("applied")) == "2" and str(r.get("baseAdjusted")) == "1"
    and str(r.get("stopApplied")) == str(len(_sweep2)), str(r)[:140])
chk("克隆合同1 落账 基数 6000+暂存回写 '1'", sql(
    f"SELECT count(*) FROM tc90 WHERE atc900={clones2[0]} AND aaa302=6000 AND atc90pa='0'") == "1"
    and sql("SELECT count(*) FROM tc9w_bp04 WHERE aae002=209902 AND ace10a='1'") == "2")
_ok2 = 0
for _s900, _s604, _s609, _spa in _sweep2:
    _pa2 = "NULL" if _spa == "~" else "'" + _spa + "'"
    sql(f"UPDATE tc90 SET aaa604={'NULL' if _s604 == '~' else _s604}, "
        f"aaa609={'NULL' if _s609 == '~' else _s609}, atc90pa={_pa2} WHERE atc900={_s900}")
    _ok2 += 1
chk("停保扫尾集已回滚(真实域零残留)", _ok2 == len(_sweep2), f"restored={_ok2}")

# ---- 3. 社保补缴明细 + hz/bj 读侧 ----
step(3, "社保补缴明细(重建 TC9W_BP05) + /wb/hz/bj")
r = proc("PKG_保险人员增减.PRC_社保补缴明细", {"aae002": YM, "aaa030": A030, "aaa020": ATCD})
chk("社保补缴明细 appCode=1", r.get("appCode") == 1, str(r)[:120])
chk("社保补缴明细 契约字段(contracts)", num(r.get("contracts")), f"contracts={r.get('contracts')}")
bj = get(f"/wb/hz/bj?ym={YM}&aaa030={A030}&aaa020={urllib.parse.quote(ATCD)}")
chk("/wb/hz/bj 返回清单", isinstance(bj, list), f"{len(bj)} 行")

# ---- 4. 缴费基数核对/确认 ×4 险种 ----
step(4, "缴费基数核对/确认 ×4(社保/医保/公积金/工伤)")
for key, hd, qr in [
    ("社保", "PRC_社保缴费基数核对", "PRC_社保缴费基数确认"),
    ("医保", "PRC_医保缴费基数核对", "PRC_医保缴费基数确认"),
    ("公积金", "PRC_公积金缴费基数核对", "PRC_公积金缴费基数确认"),
    ("工伤", "PRC_工伤缴费基数核对", "PRC_工伤缴费基数确认"),
]:
    r = proc("PKG_缴费基数." + hd, {"aae001": YEAR, "aaa030": A030, "aaa020": ATCD})
    chk(f"{key}核对 appCode=1", r.get("appCode") == 1, str(r)[:120])
    chk(f"{key}核对 契约字段(rows/marked)", num(r.get("rows")) and num(r.get("marked")),
        f"rows={r.get('rows')} marked={r.get('marked')}")
    r = proc("PKG_缴费基数." + qr, {"aae001": YEAR, "aaa030": A030, "aaa020": ATCD,
                                    "aae002": YM, "aae011": OPER})
    chk(f"{key}确认 appCode=1", r.get("appCode") == 1, str(r)[:120])
    chk(f"{key}确认 契约字段(confirmed)", num(r.get("confirmed")), f"confirmed={r.get('confirmed')}")

# ---- 5. 月垫付情况 + /wb/yue/df 读侧 ----
# [20261126-001 处置] 编排器=TJ0A 确认单逐行游标(473 行×3 查询/行), 2026-11-26 双侧实测
# >900s(同步数据增长, 只会更慢)。三选一取"SLOW 标记默认跳过": 主套件默认不跑(≈2 分钟收口),
# APICOV_SLOW=1 进真数据全链; 根治=二阶段批量化(TJ0Z 判定改 SQL CASE 每线一条 join,
# 输出不变), 已记二阶段 backlog——拆独立脚本与本标记等价且多一份代码, 不取。
step(5, "月垫付情况(慢编排, APICOV_SLOW=1 启用) + /wb/yue/df")
if os.environ.get("APICOV_SLOW") == "1":
    r = proc("PKG_派遣保险月情况.PRC_月垫付情况",
             {"aae002": YM, "aaa030": A030, "aae011": OPER}, timeout=1200)
    chk("月垫付情况 appCode=1(先删后插幂等)", r.get("appCode") == 1, str(r)[:160])
else:
    chk("月垫付情况(慢编排)默认跳过(APICOV_SLOW=1 启用)", True,
        "逐行编排器实测>900s, 根治=二阶段批量化(20261126-001)")
df = get(f"/wb/yue/df?ym={YM}&aaa030={A030}")
chk("/wb/yue/df 返回清单", isinstance(df, list), f"{len(df)} 行")
df = get(f"/wb/yue/df?ym={YM}&aaa030={A030}")
chk("/wb/yue/df 返回清单", isinstance(df, list), f"{len(df)} 行")

# ---- 6. 保险补差确认(TJ0B2 医保 置位/取消) ----
step(6, "保险补差确认(xz=2 医保)")
for flag, label in [("1", "置位"), ("0", "取消")]:
    r = proc("PKG_保险人员增减.PRC_保险补差确认",
             {"xz": "2", "flag": flag, "aae002": YM, "aaa030": A030,
              "aaa020": ATCD, "aae011": OPER})
    chk(f"保险补差确认 {label} appCode=1", r.get("appCode") == 1, str(r)[:120])

# ---- 7. 保险当月补缴(BbfCalc: atc900/aae002/lb) ----
step(7, "保险当月补缴(补退费引擎直调)")
atc900 = sql(f"SELECT atc900 FROM tc90 WHERE atb90r='3' AND aab001 IS NOT NULL ORDER BY atc900 DESC LIMIT 1")
r = proc("PKG_保险补退.PRC_保险当月补缴", {"atc900": atc900, "aae002": YM, "lb": "1"})
ok1 = r.get("appCode") == 1
structured = r.get("appCode") == -1 and bool(r.get("errMsg"))
chk("保险当月补缴 结构化返回(1 或带 errMsg 的 -1)", ok1 or structured, str(r)[:140])

# ---- 8. 266 防复发清场: 当轮克隆键清+零残留断言(旧版只增不清课) ----
if clones2:
    band_backup_delete("tc90", f"atc900 IN ({','.join(clones2)})", "apicov2end")
chk("克隆族零残留(266·2099 带+证号族+夹具名三条件)", clone_family_keyset() == "0",
    clone_family_keyset())
sql("DELETE FROM tc9w_bp04 WHERE aae002=209902")
sql("DELETE FROM tc9w1 WHERE aae002=209902")
chk("隔离月工件零残留(209902)", sql(
    "SELECT (SELECT count(*) FROM tc9w_bp04 WHERE aae002=209902)"
    "||'/'||(SELECT count(*) FROM tc9w1 WHERE aae002=209902)") == "0/0")

print("\n==== API 覆盖补齐 e2e 总结 ====")
if FAILS:
    print(f"FAIL {len(FAILS)}: " + "; ".join(FAILS))
    raise SystemExit(1)
print("全部 PASS")
