**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 10 页**

## 主要结果

对每个充分大的 $X$，取 $X<D=pq\le2X$，其中两个素数均为 $3\bmod 4$，间隔有界。在至少 $\gg\sqrt X/(\log X)^C$ 个不同判别式上，稿件给出奇普通类数以及

$$
h_D\ll_\varepsilon
\frac{\sqrt D\sqrt{\log_2 D}}
 {(\log D)^{5/2}(\log_3 D)^{1-\varepsilon}} .
$$

$\log_j$ 表示迭代对数。素数簇的构造还允许两组给定大小的素数之间的全部交叉乘积同时满足相应条件。文章保留筛法和欧拉积控制，将[非平方范数估计](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/fixed-norm-regulators/)用在第二种截断上。

## 适用范围与缺口

上界仍随 $D$ 增长。原构造中 3 和 5 均分裂，与要求 5 惰性的筛选族不相交。[固定 3 的短欧拉积判据](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)可用于两族，已有的 65.01% 筛选比例只适用于后者。

## 核查记录

有限检查包含 5,422 对素数，其中 1,286 对用第二种类数算法交叉核验。固定间隔 120 的另一次试验仅检验判据。

[素数对与局部条件](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/odd-prime-cluster-checks.json) · [素数簇代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_odd_prime_clusters.py) · [独立的固定间隔样本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/euler-three-checks.json)

**优先复核**　重点核查分块素数筛所需的一致性、欧拉积尾部的例外数与不交簇的比较，以及同一簇内全部交叉乘积的同时控制。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
