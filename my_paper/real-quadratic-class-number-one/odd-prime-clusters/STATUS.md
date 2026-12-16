# 有界素数簇中的小奇类数

研究稿 · 素数筛与调节子估计待独立复核。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `odd-class-numbers-from-prime-clusters.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 10 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

有限检查包含 5,422 对素数，其中 1,286 对用第二种类数算法交叉核验。固定间隔 120 的另一次试验仅检验判据。

[素数对与局部条件](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/odd-prime-cluster-checks.json) · [素数簇代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_odd_prime_clusters.py) · [独立的固定间隔样本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/euler-three-checks.json)

上界仍随 $D$ 增长。原构造中 3 和 5 均分裂，与要求 5 惰性的筛选族不相交。[固定 3 的短欧拉积判据](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)可用于两族，已有的 65.01% 筛选比例只适用于后者。

## 待独立审查

重点核查分块素数筛所需的一致性、欧拉积尾部的例外数与不交簇的比较，以及同一簇内全部交叉乘积的同时控制。
