# -*- coding: utf-8 -*-
"""probe353 (353 批·I048 P3 tdhac 消费面+写键整域批·纯读面形制):
  ⚠红线裁量继承(卷41·单353铁条): 统计键 jsid_tj 系写重灌面(tj0z1 DELETE+INSERT 无键域隔离·
  12册 §13 ⚠并发两经办人统计同月互相覆盖)——probe 绝不调 /proc PRC_劳务派遣单位经营情况统计表
  handle·只做注册面断言+iframe 消费纯读+QS 数据纯读。零夹具零 DELETE 循环=319 纯读面合法形制
  差异如实申报(零自产域·S9 seq 账平零 delta+SWEEP 只读不变式)。

  腿:
  S0  批始快照: tj0z1 census 前拍(count+iflock/dtype 分布+max(aae002))+SEQS snap(audit_id+
      业务族代表)+audit id 基线(AU0=max(id))+AA03 census(QS 数据源)。
  W1  /proc 注册面断言: GET /proc 含 PKG_统计报表.PRC_劳务派遣单位经营情况统计表(零调用=
      红线·接线验证形注册在册 TdStatCases.kt :1426-1432 四参)。
  W2  iframe 消费通道纯读: GET /wb/report-pilot/static?reportId=4a530736-cf27-4b14-abe2-
      dbb6290372a2&aae002=202611&aaa030=1&aae011=jiaq → 400 诚实呈现(unknown reportId·
      ReportPilotController.kt :223 else throw·O04b 旧端同参=引擎错误页同形·通道替换面声明)
      + body 含 unknown reportId + 零 audit 增量(static unknown 支无 audit.log)。
  W3  消费通道对照面(已分发支形制活证): GET /wb/report-pilot/static?reportId=efe54027… 缺参
      → 400 atb930 required(分发四支形制活证=通道面健在非全 400)。
  W4  QS 数据通道纯读: GET /interaction/REQ-b073b82638ac4c27b2a6906fa12155dd?store=aa03Store
      &aaa031__like=吉林&page=1&pageSize=30 → totalCount>=1+行含 aaa030/aaa031/aaa032/aaa033
      四列(旧 qs_aa03 popup 三列+值列=QuickSearchConfig.xml :2986-2993 LIKE '%?%' 包含形)。
  W5  tj0z1 census 后拍==前拍(零写不变式: 本批 probe 零写面=红线+纯读)。
  S9  终局: SEQS deltas 全零(业务+audit 均零=纯读面)+SWEEP(本批零自产域=无清场循环·不变式
      =tj0z1 前后等已由 W5 承担)+aa03 census 前后等。

  run 规约: python3 scripts/ddcp353/probe353.py run<N>·废跑如实(各 run 自录·后继 S0 吸收)。
"""
import json, sys, urllib.request, urllib.parse

BASE = "http://localhost:8080"
PG = ["psql", "-h", "localhost", "-U", "rcpq", "-d", "rainbow_rcpq", "-t", "-A", "-c"]
ENV = dict(**dict(__import__("os").environ), PGPASSWORD="rcpq_dev")

def psql(sql):
    import subprocess
    r = subprocess.run(PG + [sql], capture_output=True, text=True, env=ENV)
    if r.returncode != 0: raise RuntimeError(f"psql fail rc={r.returncode}: {r.stderr.strip()}")
    return r.stdout.strip()

def get(path, expect_json=True):
    req = urllib.request.Request(BASE + path)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = resp.read().decode("utf-8", "replace")
            return resp.status, body
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

SEQS = ["wb_audit_log_id_seq"]  # 业务族本批零涉=纯读面·audit 亦零(全 GET); 代表件+账平断言面
TJ_CENSUS = ("SELECT count(*)||'/'||coalesce(max(aae002)::text,'␀') FROM tj0z1 "
             "WHERE iflock='0' AND dtype='1'")
AA03_CNT = "SELECT count(*) FROM aa03"

def snap_seqs():
    out = {}
    for s in SEQS:
        v = psql(f"SELECT last_value, is_called FROM {s}")
        last, called = [x.strip() for x in v.split("|")]
        out[s] = int(last) + (1 if called == "t" else 0)
    return out

def main(run):
    P, F = [], []
    def chk(name, ok, det=""):
        (P if ok else F).append(name)
        print(f"[{'PASS' if ok else 'FAIL'}] {name} {det}")

    # ── S0 批始快照 ──
    tj0 = psql(TJ_CENSUS)
    aa0 = psql(AA03_CNT)
    au0 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
    sq0 = snap_seqs()
    print(f"S0 tj0z1(census)={tj0} aa03={aa0} AU0={au0} SEQS0={sq0}")

    # ── W1 /proc 注册面断言(零调用=红线) ──
    st, body = get("/proc")
    procs = body  # 文本含全部 procName
    chk("W1 /proc 注册面含 PRC_劳务派遣单位经营情况统计表",
        st == 200 and "PKG_统计报表.PRC_劳务派遣单位经营情况统计表" in procs)

    # ── W2 iframe 消费通道(4a530736 → 400 诚实·纯读零 audit) ──
    # run2 课: 400 body=Spring 默认 error JSON(server.error.include-message=never 形制·
    # reason「unknown reportId: …」不落 body)→断言=status 400+{"status":400,"path":
    # "/wb/report-pilot/static"} 形(诚实呈现=状态面·reason 面在 ResponseStatusException
    # 源 ReportPilotController.kt :223·O04b 旧端同参=引擎错误页同形通道替换面声明不变)
    rid = "4a530736-cf27-4b14-abe2-dbb6290372a2"
    q = urllib.parse.urlencode({"reportId": rid, "aae002": "202611", "aaa030": "1", "aae011": "jiaq"})
    st2, body2 = get("/wb/report-pilot/static?" + q)
    chk("W2a static 4a530736=400 诚实(status:400+static path 形)",
        st2 == 400 and '"status":400' in body2 and "/wb/report-pilot/static" in body2,
        f"status={st2} body={body2[:80]}")
    au_w2 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
    chk("W2b static unknown 支零 audit(纯读通道)", au_w2 == au0, f"delta={au_w2-au0}")

    # ── W3 消费通道对照面(已分发支缺参=400 形制活证·body 同 include-message=never 形) ──
    st3, body3 = get("/wb/report-pilot/static?reportId=efe54027-32fb-4df1-9af0-cd2e6c779d4d")
    chk("W3 static 已分发支缺参=400 形制活证(efe54027 缺 atb930)",
        st3 == 400 and '"status":400' in body3 and "/wb/report-pilot/static" in body3, f"status={st3}")

    # ── W4 QS 数据通道纯读(aa03 三列+值列) ──
    q4 = urllib.parse.urlencode({"store": "aa03Store", "aaa031__like": "吉林", "page": "1", "pageSize": "30"})
    st4, body4 = get("/interaction/REQ-b073b82638ac4c27b2a6906fa12155dd?" + q4)
    d4 = json.loads(body4)
    rows = d4.get("rows") or []
    cols_ok = all(all(c in r for c in ("aaa030", "aaa031", "aaa032", "aaa033")) for r in rows)
    chk("W4 QS aa03 通路totalCount>=1+四列齐(旧 qs_aa03 三列+值列)",
        st4 == 200 and d4.get("totalCount", 0) >= 1 and rows and cols_ok,
        f"total={d4.get('totalCount')} rows={len(rows)}")

    # ── W5 tj0z1 零写不变式 ──
    tj1 = psql(TJ_CENSUS)
    chk("W5 tj0z1 census 前后等(零写不变式·红线面零实弹)", tj1 == tj0, f"{tj0} -> {tj1}")

    # ── S9 终局: seq 账平全零+SWEEP(零自产域)+aa03 前后等 ──
    sq1 = snap_seqs()
    deltas = {s: sq1[s] - sq0[s] for s in SEQS}
    chk("S9a SEQS deltas 全零(纯读面·业务+audit 均零)", all(v == 0 for v in deltas.values()), f"{deltas}")
    aa1 = psql(AA03_CNT)
    chk("S9b aa03 census 前后等(QS 纯读)", aa1 == aa0, f"{aa0} -> {aa1}")
    au1 = int(psql("SELECT coalesce(max(id),0) FROM wb_audit_log"))
    chk("S9c audit delta 全零(全 GET 纯读面)", au1 == au0, f"delta={au1-au0}")

    n, tot = len(P), len(P) + len(F)
    print(f"\n== probe353[{run}] {n}/{tot} {'ALL PASS' if not F else 'FAIL: ' + '; '.join(F)}")
    return 0 if not F else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "run1"))
