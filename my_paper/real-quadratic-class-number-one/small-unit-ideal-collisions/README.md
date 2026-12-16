**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 4 页**

## 主要结果

令 $N_g(y)$ 为落在普通理想类 $g$、范数不超过 $y$ 的本原整理想数。记 $P=\sum_g N_g(y)$、$B=\sum_gN_g(y)^2$，并令 $Y=2y\sqrt{\epsilon_D/D}$，其中 $\epsilon_D>1$ 是基本单位。在 $1\le y\le\sqrt D/4$ 时，稿件给出

$$
0\le B-P\ll_\varepsilon D^\varepsilon
\left(\frac{y^2}{\sqrt D}\log(2+Y)+Y\right).
$$

若 $Y<1$，差恰为零。当 $\epsilon_D\le D^{1-\delta}$ 且 $D^{1/4+\sigma}\le y\le D^{1/2-\theta}$ 时，几乎每个小本原理想都独占一个类。

## 适用范围与缺口

结论适用于小基本单位、类数随判别式增长的域。其用途是检验小理想覆盖界的尺度，不能把碰撞稀少解释成类群平凡。

## 核查记录

附同一普通类群计数程序的有序对自检，可用来核对 B 的两种计数方式。该数据没有单独检验本稿的所有渐近结论。

[有序对自检](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/unweighted-ideal-variance-checks.json) · [计数代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_unweighted_ideal_variance.py)

**优先复核**　核对有理生成元对应的对角项、非有理生成元的单位区间、理想除子重数以及从上界到渐近式所需的 Burgess 和 Siegel 输入。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
