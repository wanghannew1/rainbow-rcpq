# -*- coding: utf-8 -*-
"""353 final_count_check(339..351 形·实施摘池批版·迁移串分锚续守):
  迁移串「pending 53→52·已实施 105→106」(353 批史实·判例形)三合法位(arow+headline+§二节头)各恰 1。
  史迁移串「pending 56→53·已实施 102→105」(351)「57→56·101→102」(349)「58→57·100→101」(347)
  「61→58·97→100」(345)「96→97」(337)续守勿删史。
  353 专项随记: I048 P3 行 cell(红线裁量+400 诚实+QS 形变+已实施候验+摘池)++
  活头补钉(池③3/池④40/铁律8 52)+§六 I048 降档+净发现① 抬段随记面。
  四数: (a) 158 恒/pending 53→52/池④ 41→40(强 4→3)/池③ 3 恒/五段和 52。
"""
import re, pathlib
doc = pathlib.Path("docs/ui-parity/04-gap-总清册.md").read_text(encoding="utf-8")
i048 = pathlib.Path("docs/ui-parity/I048-tdhac.md").read_text(encoding="utf-8")
zong = pathlib.Path("docs/ui-parity/00-总表.md").read_text(encoding="utf-8")
lines = doc.splitlines()
headline_ln = next(l for l in lines if l.startswith("## 四 分池排波"))
pool4_ln = next(l for l in lines if l.startswith("### 池④"))
pool3_ln = next(l for l in lines if l.startswith("### 池③"))
arow_ln = next(l for l in lines if l.startswith("| (a) 待补"))
s2_048 = next(l for l in lines if l.startswith("### I048-tdhac"))
def cnt_line(line, pat): return len(re.findall(pat, line))
sec6, on = [], False
for l in lines:
    if re.match(r"^## 六 ", l): on = True; continue
    if on and re.match(r"^## 七 ", l): break
    if on: sec6.append(l)
s6_048 = next((l for l in sec6 if re.match(r"\|\s*I048", l)), "")
m_p3 = next((l for l in lines if "| I048 ③.9 P3 |" in l), "")
checks = [
    ("headline pending=52(§四行锚定)", cnt_line(headline_ln, r"a 类 52 pending 行") == 1),
    ("池④节头=40(### 池④行锚定)", cnt_line(pool4_ln, r"（40 行〔") == 1),
    ("池③节头=3(### 池③行锚定·恒)", cnt_line(pool3_ln, r"（3 行）〔") == 1),
    ("强弱合计 3+37+0=40", doc.count("强 3＋弱 37＋未标 0＝40 行") == 1),
    ("五段和串 52(恰1·史串 53/56/57 保留另位)", doc.count("五段和 6+1+3+40+2=52 互恰") == 1
     and doc.count("五段和 6+1+3+41+2=53 互恰") == 1 and doc.count("五段和 6+1+5+42+2=56 互恰") == 1
     and doc.count("五段和 6+1+5+43+2=57 互恰") == 1),
    ("(a) 158 恒", cnt_line(arow_ln, r"\| \(a\) 待补 \| \*\*158\*\*") == 1),
    ("(a)行 迁移串「pending 53→52·已实施 105→106」(上下文锚定·行内恰1)", cnt_line(arow_ln, r"＝pending 53→52·已实施 105→106") == 1),
    ("headline 迁移串「已实施 105→106」(合法位1·行内恰1)", cnt_line(headline_ln, r"已实施 105→106") == 1),
    ("§二 I048 节头 迁移串「pending 53→52·已实施 105→106」(合法位2·恰1)", cnt_line(s2_048, r"pending 53→52·已实施 105→106") == 1),
    ("史迁移串「pending 56→53·已实施 102→105」双位续守勿删史(351·§三a史+§二I007节头)", doc.count("＝pending 56→53·已实施 102→105") == 2),
    ("史迁移串「已实施 102→105」三位续守(351·headline史+§三a史+§二I007节头)", doc.count("已实施 102→105") == 3),
    ("史迁移串「pending 57→56·已实施 101→102」续守勿删史(349)", doc.count("＝pending 57→56·已实施 101→102") == 1),
    ("史迁移串「pending 58→57·已实施 100→101」续守勿删史(347)", doc.count("＝pending 58→57·已实施 100→101") == 1),
    ("史迁移串「pending 61→58·已实施 97→100」续守勿删史(345)", doc.count("＝pending 61→58·已实施 97→100") == 1),
    ("史迁移串「已实施 96→97」续守勿删史(337)", doc.count("已实施 96→97") >= 2),
    ("§六 I048=0 且 353 bracket 在册", "353 批 -1＝P3 摘池＝已实施候验" in s6_048 and "| 0〔**353 批 -1" in s6_048),
    ("§二 I048 节头 353 迁移串形", cnt_line(s2_048, r"〔\*\*353 批＝P3 摘池＝已实施候验·pending 53→52·已实施 105→106·回执 354\*\*〕") == 1),
    ("I048 P3 行 cell 断言(红线裁量继承+统计门 verbatim+400 诚实+QS 承载形变+已实施候验+摘池)",
     "红线裁量继承兑现" in m_p3 and "请校验必录项目!" in m_p3 and "4a530736" in m_p3
     and "400 诚实" in m_p3 and "险金户头选择" in m_p3 and "承载形变申报" in m_p3
     and "(a)→**已实施候验**（353 批·回执 354）" in m_p3 and "摘池（353 批·回执 354）" in m_p3),
    ("(a) 行内三活头补钉(池④40/铁律8 52·353 bracket 前置+池③3 史位续守)",
     cnt_line(arow_ln, r"界面件池 40〔\*\*353 批 -1 实施摘池＝41→40") == 1
     and cnt_line(arow_ln, r"铁律8 节 2＝52〔\*\*353 批 -1 一步到位＝53→52") == 1
     and cnt_line(arow_ln, r"后端过程池 3〔\*\*351 批 -2＝") == 1),
    ("353 随动面计数(摘池不动总数1+headline1+池④节头1+池④行内1+一步到位1+合计1+bullet1+p3cell1)",
     doc.count("353 批 -1 实施摘池不动总数") == 1 and doc.count("353 批 -1 实施摘池＝53→52") == 1
     and doc.count("353 批 -1 实施摘池＝41→40") == 2
     and doc.count("353 批 -1 一步到位＝53→52·界面件池 41→40") == 1
     and doc.count("353 批 -1 实施摘池＝一行强件＝I048 P3") == 2
     and doc.count("| I048 ③.9 P3 | (a)→**已实施候验**（353 批·回执 354）") == 1),
    ("351 随动面续守(判死结案42→41×2+M24/M25 5→3×2+一步到位56→53×1+p3cell×2+判死cell×1)",
     doc.count("351 批 -1 判死结案摘池＝42→41") == 2
     and doc.count("351 批 -2＝I007 M24/M25 已实施候验摘池＝5→3") == 2
     and doc.count("351 批 -1 一步到位＝56→53") == 1
     and doc.count("(a)→**已实施候验**（181 批已在码") == 2
     and doc.count("| I007 ③.9 M23 | (a)→**判死结案**（351 批") == 1),
    ("349/347/345/341/339 史 bracket 续守(N349=1/N347=1/N345=1/N341=4/N339=4)",
     doc.count("〔**349 批 -1 实施摘池不动总数") == 1 and doc.count("〔**347 批 -1 实施摘池不动总数") == 1
     and doc.count("〔**345 批 -3 实施摘池不动总数") == 1
     and doc.count("〔**341 批 0 动＝TB90 ghost 清偿第二波") == 4 and doc.count("〔**339 批 0 动＝TB90 ghost 直连面收尾批") == 4),
    ("I048 册 §⑪兑现+§⑫实施备案 双新节", "## ⑪ 兑现（353 批" in i048 and "## ⑫ 实施备案（353 批" in i048),
    ("I048 册 净发现① 随记在册(seq_tc90_list_ikey+抬段+floor 复拍)", "seq_tc90_list_ikey" in i048
     and "18/18 ALL PASS" in i048 and "TC90_LIST.hbm.xml :13-14" in i048),
    ("00-总表 I048 双 cell 353 兑现(恰1×2)+史 cell 续守(I007 351=1)",
     zong.count("〔**353 批 兑现＝消费面＋写键整域落地摘池＝query.js hac 页签＋统计键红线裁量继承") == 1
     and zong.count("〔**353 批 兑现摘池＝消费面＋写键整域落地·统计键红线裁量继承零实弹·回执 354**〕") == 1
     and zong.count("〔**351 批 兑现＝波 D「tdbd 弹窗级批」") == 1),
]
fails = [c for c in checks if not c[1]]
for name, okv in checks:
    print(f"[{'PASS' if okv else 'FAIL'}] {name}")
ok = len(checks) - len(fails)
print(f"\n== 353_final_count_check {ok}/{len(checks)} {'ALL PASS' if not fails else 'FAIL'}")
raise SystemExit(0 if not fails else 1)
