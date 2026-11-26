# 项目状态

已推导 [A204679 完整生成函数](PROOF.md) 与递推式，配有[复核程序](verify.py)。

## 查新记录 · 2026-11-27

[OEIS 原始记录](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A204/A204679.seq) 的公式栏列为经验式；[jOEIS 对应实现](https://github.com/archmageirvine/joeis/blob/master/src/irvine/oeis/a204/A204679.java) 以 `Conjectural` 标注，直接输入生成函数系数。A204685 与 A205161 同列交叉引用；搜索了 “A204679 proof recurrence Burnside”, “A204685 two columns no occurrence three equal” 及命名轨道、单列连续三相等相关表述。 [TrureTuring 研究树](https://github.com/the-omega-institute/trureturing-mdbook/tree/9157b1e1c7f3911a2649842896a35b120490f983) 的完整目录没有该编号或上述母表的条目。检索到的同题记录为 OEIS 与复述其公式的页面。

Burstein 与 Mansour 的[定理 3.1](https://dmtcs.episciences.org/320/pdf)给出具名单列中三个相同字母连续出现的计数；取零次即得本题的单列因子。本题再对两列同时换色，平均的是单列固定点数的平方。
