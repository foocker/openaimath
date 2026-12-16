**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 17 页**

## 主要结果

令 $t_D$ 为普通类群中被 5 消去的元素数。对正基本判别式允许指定有限多个固定的局部条件。记满足这些条件且 $1<D\le X$ 的集合为 $\mathcal A(X)$。在所列格点和指数和估计下，稿件得到

$$
\lim_{X\to\infty}\frac{1}{|\mathcal A(X)|}
\sum_{D\in\mathcal A(X)}t_D=\frac65.
$$

实二次域的单位指数变换行列式为 5。每个五阶扭结元素给出五种标记，主类的一种标记在计数中消失，因而实际计数对象为 $5t_D-1$。把实测度与局部密度相乘，预测其平均值是 5。

若证明成立，每个上述局部族中 $5\nmid h_D$ 的相对下密度至少为 $19/20$。在全体正基本判别式中，结合 Davenport–Heilbronn 的三阶扭结均值，$(h_D,15)=1$ 的下密度至少为 $47/60$。

## 适用范围与缺口

本稿使用[有界平均稿](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/bounded-average-five-torsion/)的加权尾界，另需 Pagano 稿件的五次相位抵消、均方和局部测度估计。它没有随模数增长的一致误差，无法据此断言在素数判别式或奇类数族也有相同比例。把这一步变成可检验假设的筛法见[五分之一门槛稿第 1.1 节](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)。

## 核查记录

复算了 20,000 组生成元、20,000 组相位和 99 个局部基本值的检查。另对 $1<D\le10^6$ 的 303,957 个域逐一统计，五阶扭结总量为 354,245，五秩至少为 2 的有 3 个。有限均值约 1.1654，不能代替极限证明。

[代数与相位核验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/mean-five-torsion-checks.json) · [局部检查代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_mean_five_torsion.py) · [分族统计](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/coprime-fifteen-checks.json) · [类群计数代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_coprime_fifteen.py)

**优先复核**　逐项核对实嵌入标记、消失的主类标记、非极大整环筛、两次 Poisson 变换和 Pagano 定理 5.7 与 C.31 的适用范围。对外部文献的核查止于所引用的命题和归一化。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
