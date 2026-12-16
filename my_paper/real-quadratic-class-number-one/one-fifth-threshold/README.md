**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 19 页**

## 主要结果

在普通类数与 6 互素的族上，非平凡类数至少为 5。稿件将类数一的比例写成两个去重窗口的归一化平均增量，并构造支撑半径逼近 $h_DR_D/5$ 的带符号单位和。这里的最优性限于文中的线性恒等式。

另有一条适用于奇类数且 3 分裂的路径。取 $X<D\le2X$、固定 $A>1$，计算

$$
b_D=\left\lfloor\frac{\sqrt D}{2}
\prod_{p\le(\log(2X))^A}
(1-\chi_D(p)/p)^{-1}\right\rfloor .
$$

令 $M_D$ 计数 $x,z>0$、$|x^2-Dz^2|=12$、$x<2^{b_D}$ 的整数解。由 Lamzouri 命题 3.2 和文中的整数判据，在至多 $X^{1/A+o(1)}$ 个例外之外，$h_D=1$ 当且仅当 $M_D$ 等于 1 或 2。此归约不需预先筛去三阶扭结，适用于[有界素数簇](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/odd-prime-clusters/)中 3 分裂的情形。

**降低门槛还需要的输入**　若[五阶扭结均值稿](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/mean-real-quadratic-five-torsion/)给出的总量上界成立，并能证明第 1.1 节对指数 5 子群的平均余项条件到 $X^{1/12}$，结合项目已有的三阶筛，原始混合族中至少约 5.04% 的类数可与 30 互素。在这一子族，主分裂比例的充分门槛可从 $1/5$ 降为 $1/7$。这两项平均估计均尚待证明。

## 适用范围与缺口

取 $A=3$，若能在无界多个尺度上使至少一次命中的域数减去至少三次命中的域数达到 $\gg X^{1/3+\delta}$，其中 $\delta>0$ 固定，就可推出无穷性。这个下界尚未得到。有限样本中没有误判，也不能保证任一新判别式都判对。

## 核查记录

取 $A=3$，对 1,857,957 个域比较普通类数枚举，1,423,999 个命中。另对 304 个固定间隔 120 的域独立测试，241 个命中。两组均无误判。截断值和解数的计算不读取类数。 原始混合族中有 1,505,240 个域的类数与 30 互素。

[短欧拉积核验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/euler-three-checks.json) · [精确区间核验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/three-window-census.json) · [去重窗口](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/one-fifth-checks-large.json) · [独立复算代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_euler_three.py) · [五阶扭结筛](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/screened-five-checks.json)

**优先复核**　分开复核精确窗口、欧拉积近似的例外集，以及依赖角度分布和三阶扭结筛选的平均恒等式。对去重窗口需在同一域中按有理素数去重。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
