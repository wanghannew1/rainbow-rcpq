# -*- coding: utf-8 -*-
"""351 final_count_check(339/341/345/347/349 形·摘池批版·迁移串分锚续守):
  迁移串「pending 56→53·已实施 102→105」(351 批史实·判例形)双合法位(headline+§三(a) 行内)各恰 1。
  史迁移串「pending 57→56·已实施 101→102」(349)「pending 58→57·已实施 100→101」(347)
  「pending 61→58·已实施 97→100」(345)「已实施 96→97」(337)续守勿删史。
  351 专项随记: M24 PRC_PASS_JS 勘正+M25 id_pass_no 定谳+M23 判死 cell+池①随记+(a) 行内三活头补钉。
  四数: (a) 158 恒/pending 56→53/池③ 5→3/池④ 42→41(强 5→4)/五段和 53。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i007 = pathlib.Path("docs/ui-parity/I007-tdbd.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
pool3_ln = next(l for l in lines if l.startswith("### 池③"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
def cnt_line(line, pat): return len(re.findall(pat, line))
sec6, on = [], False
for l in lines:
    if re.match(r"^## 六 ", l): on = True; continue
    if on and re.match(r"^## 七 ", l): break
    if on: sec6.append(l)
s6_007 = [l for l in sec6 if re.match(r"\|\s*I007", l)]
s2_007 = next(l for l in lines if l.startswith("### I007-tdbd"))
m23 = next((l for l in lines if "| I007 ③.9 M23 | (a)→**判死结案**" in l), "")  # M23 行首=| M23 |·该串系第三 cell
m24 = next((l for l in lines if l.startswith("| M24 |")), "")
m25 = next((l for l in lines if l.startswith("| M25 |")), "")
checks = [
    ("headline pending=53(§四行锚定)", cnt_line(headline_ln, r"a 类 53 pending 行") == 1),
    ("池④节头=41(### 池④行锚定)", cnt_line(pool4_ln, r"（41 行〔") == 1),
    ("池③节头=3(### 池③行锚定)", cnt_line(pool3_ln, r"（3 行）〔") == 1),
    ("强弱合计 4+37+0=41", doc.count("强 4＋弱 37＋未标 0＝41 行") == 1),
    ("五段和串 53(恰1·史串 56/57 保留另位)", doc.count("五段和 6+1+3+41+2=53 互恰") == 1
     and doc.count("五段和 6+1+5+42+2=56 互恰") == 1 and doc.count("五段和 6+1+5+43+2=57 互恰") == 1),
    ("(a) 158 恒", cnt_line(arow_ln, r"\| \(a\) 待补 \| \*\*158\*\*") == 1),
    ("(a)行 迁移串「pending 56→53·已实施 102→105」(上下文锚定·行内恰1)", cnt_line(arow_ln, r"＝pending 56→53·已实施 102→105") == 1),
    ("headline 迁移串「已实施 102→105」(合法位1·行内恰1)", cnt_line(headline_ln, r"已实施 102→105") == 1),
    ("§三(a) 迁移串「已实施 102→105」(合法位2·行内恰1)", cnt_line(arow_ln, r"已实施 102→105") == 1),
    ("史迁移串「pending 57→56·已实施 101→102」续守勿删史(349)", doc.count("＝pending 57→56·已实施 101→102") == 1),
    ("史迁移串「已实施 101→102」双位续守(349·headline+§三a)", doc.count("已实施 101→102") == 2),
    ("史迁移串「pending 58→57·已实施 100→101」续守勿删史(347)", doc.count("＝pending 58→57·已实施 100→101") == 1),
    ("史迁移串「pending 61→58·已实施 97→100」续守勿删史(345)", doc.count("＝pending 61→58·已实施 97→100") == 1),
    ("史迁移串「已实施 96→97」续守勿删史(337)", doc.count("已实施 96→97") >= 2),
    ("§六 I007=2 且 351 bracket 在册", len(s6_007) == 1 and "351 批 -3＝M23 判死结案＋M24/M25 已实施候验摘池" in s6_007[0]),
    ("§二 I007 节头 351 迁移串", cnt_line(s2_007, r"〔\*\*351 批＝pending 56→53·已实施 102→105\*\*〕") == 1),
    ("M23 行判死结案 cell(kanA 三锚)", "判死结案" in m23 and "zzsh.js :16" in m23 and "btn_detail/doDetail 双零命中" in m23
     and "查询段整段注释死" in m23 and "摘池（351 批判死结案·回执 352）" in m23),
    ("M24 行 PRC_PASS_JS 勘正随记(已移植+铁律8 无物理删+摘池)", "TdFzCases.kt :385" in m24
     and "铁律8 AC10 二态判定＝无物理删结案" in m24 and "audit_PKG_RCPQ_FZ.sql :1878-1904" in m24
     and "(a)→**已实施候验**" in m24 and "摘池（351 批·回执 352）" in m24),
    ("M25 行 id_pass_no 定谳随记(同过程不同参数+摘池)", "非独立过程" in m25 and "paraIn=[atc900,'4']" in m25
     and "paraIn=[atc900,'3']" in m25 and "(a)→**已实施候验**" in m25 and "摘池（351 批·回执 352）" in m25),
    ("(a) 行内三活头补钉(池③3/池④41/铁律8 53·351 bracket 前置)",
     cnt_line(arow_ln, r"后端过程池 3〔\*\*351 批 -2＝") == 1
     and cnt_line(arow_ln, r"界面件池 41〔\*\*351 批 -1 判死结案摘池＝42→41") == 1
     and cnt_line(arow_ln, r"铁律8 节 2＝53〔\*\*351 批 -1 一步到位＝56→53") == 1),
    ("池① iframe bullet 351 随记", "351 批随记＝同册 M23 判死结案＋M24/M25 已实施候验摘池＝波 D tdbd 弹窗级批" in doc),
    ("tdbd 批联动 351 兑现 bracket", "351 批兑现＝波 D「tdbd 弹窗级批」＝M23 判死结案＋M24/M25 已实施候验摘池·同窗族批清账" in doc),
    ("351 随动面计数(摘池不动总数1+headline1+池④1+池③1+一步到位1+行cell2+判死1)",
     doc.count("351 批 -3 摘池不动总数") == 1 and doc.count("351 批 -3 摘池＝56→53") == 1
     and doc.count("351 批 -1 判死结案摘池＝42→41") == 2
     and doc.count("351 批 -2＝I007 M24/M25 已实施候验摘池＝5→3") == 2
     and doc.count("351 批 -1 一步到位＝56→53") == 1
     and doc.count("(a)→**已实施候验**（181 批已在码") == 2
     and doc.count("| I007 ③.9 M23 | (a)→**判死结案**（351 批") == 1),
    ("349 随动面续守(主 bracket×1+一步到位×1)",
     doc.count("349 批 -1 实施摘池不动总数") == 1 and doc.count("349 批 -1 一步到位＝57→56") == 1),
    ("347/345/341/339 史 bracket 续守(N347=1/N345=1/N341=4/N339=4)",
     doc.count("〔**347 批 -1 实施摘池不动总数") == 1 and doc.count("〔**345 批 -3 实施摘池不动总数") == 1
     and doc.count("〔**341 批 0 动＝TB90 ghost 清偿第二波") == 4 and doc.count("〔**339 批 0 动＝TB90 ghost 直连面收尾批") == 4),
    ("I007 册 §⑩兑现+§⑪实施备案 双新节", "## ⑩ 兑现（351 批" in i007 and "## ⑪ 实施备案（351 批" in i007),
    ("00-总表 I007 cell 351 兑现(恰1)+史 cell 续守",
     zong.count("〔**351 批 兑现＝波 D「tdbd 弹窗级批」") == 1 and zong.count("〔**349 批 兑现") == 1
     and zong.count("〔**347 批 兑现") == 1),
]
fails = [c for c in checks if not c[1]]
for name, okv in checks:
    print(f"[{'PASS' if okv else 'FAIL'}] {name}")
ok = len(checks) - len(fails)
print(f"\n== 351_final_count_check {ok}/{len(checks)} {'ALL PASS' if not fails else 'FAIL'}")
raise SystemExit(0 if not fails else 1)
