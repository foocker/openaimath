# 2026 年 12 月 16 日 · 有界素数簇和奇类数

[论文 PDF](../artifacts/odd-class-numbers-from-prime-clusters.pdf) · [TeX](../artifacts/odd-class-numbers-from-prime-clusters.tex) · [检验程序](../artifacts/check_odd_prime_clusters.py) · [检验记录](../artifacts/odd-prime-cluster-checks.json) · [进一步改进调节子](2026-12-16-near-square-regulators.md)

## 筛法结果

以下 $\log_j$ 表示迭代 $j$ 次的自然对数。固定整数 $s\ge1$ 和 $0<\varepsilon<1$。存在只依赖于它们的正数 $c,C,H$。对充分大的 $N$ 和任意满足 $y\to\infty,\ y\le c\log N$ 的参数 $y$，有至少

$$
 N(\log N)^{-C}\exp(-C\pi(y))
$$
个互不相交的长度为 $H$ 的区间，左端点在 $(N,2N]$。每个区间内有不相交的两组各 $s$ 个模 $4$ 余 $3$ 的素数。对从两组各取一个素数所得的全部 $s^2$ 个交叉乘积 $D=pq$，普通类数为奇数，$g=|p-q|/4$ 为不小于二的偶数，且

$$
 R_D\ge\frac{(\log D-2\log2)^2}{4\log g},\qquad
 L(1,\chi_D)\ll_{s,\varepsilon}(\log y)^{-1+\varepsilon}.
$$
所有乘积均为不同的正基本判别式。取 $y=c\log N$，得到至少 $X^{1/2-o(1)}$ 个 $D\asymp X,\ D\le X$，满足

$$
 h_D\ll_{\varepsilon}
 \frac{\sqrt D}{(\log D)^2(\log_2 D)^{1-\varepsilon}} .
$$

取 $y=(\log_2 N)\log_3 N$ 时数量达到 $\sqrt X/(\log X)^C$。另稿 [小非平方范数与调节子](../artifacts/nonsquare-norms-near-a-square.pdf) 在这一范围把 $(\log D)^2$ 提高到 $(\log D)^{5/2}/\sqrt{\log_2 D}$，同时保留 $(\log_3 D)^{1-\varepsilon}$ 的分母因子。

## 证明的关键

项目先前的 [有界素数间隔札记](../artifacts/bounded-gap-regulator.md) 对所有素数对预先要求同样的负平均相关性。对 $k$ 个符号，其和的平方非负，限制了共同的负相关幅度至多为 $1/(k-1)$。

新稿将 Banks–Freiberg–Maynard 分组筛中的每个块标记为一个汉明立方体顶点。筛后有固定正比例的顶点各给出至少 $s$ 个素数。由有界差分不等式，任意密度至少 $\sigma$ 的顶点集含有一对顶点，至多在 $\sqrt{2d\log(1/\sigma)}$ 个坐标上一致。预先按素数的递增顺序循环指定各坐标的 Legendre 符号，筛后选择这两个顶点，得到交叉相关性至多 $-1+\varepsilon$。

证明对所有合法的初始剩余类计数。对 $y$ 到 $c\log N$ 之间的素数，使用中国剩余定理给出的独立性。后面的尾段在各剩余类中用高阶矩，并应用 Lamzouri 的截断欧拉乘积定理。筛法只要求公共因子 $W$ 平方自由，模数可取 $2Wr$，故能指定模 $4$ 的剩余类。

令 $t=(p+q)/2,\ \gamma=(t+\sqrt D)/2,\ J=(g,\gamma)$。由 $\gamma^2=t\gamma-g^2$ 和 $(g,t)=1$ 得 $J^2=(\gamma)$。普通类数为奇数，所以 $J$ 主，范数为 $g$。把它的生成元和单位的乘积写成二维格点，用 Minkowski 菱形估计得到显式调节子界。

最后一节另用项目中 Hecke 特征的估计，对此稀疏族在 $X^\lambda$ 附近给出主分裂素数的相对渐近，$\lambda>8/5$。前述奇类数估计独立于这一节。

## 检验

在 artifacts 目录运行

~~~powershell
python -B check_odd_prime_clusters.py --limit 7000 --gap 384 --cross 1200000 --output odd-prime-cluster-checks.json
~~~

- 5,422 个算术样本均有奇类数，并在整数运算中核实平方根理想的主性、生成元和调节子下界。其中 1,286 个使用第二种约化实现核对。
- 穷举维数一至四的全部 65,808 个非空顶点子集，另检验 336 个分组配置。
- 以 $7052230127478119$ 开头、公差为 $24$ 的四个素数，前两个与后两个的全部交叉乘积在 $79,83,89,97,101$ 处的二次特征均为 $-1$。这是小规模同余编码例子。
- 样本中 4,189 个域的类数为一，最大类数为 $429$。有限样本无法证明渐近结论。

原题尚未解决。上述结论为内部研究稿，尚未由独立审稿人核实，也未主张文献优先权。
