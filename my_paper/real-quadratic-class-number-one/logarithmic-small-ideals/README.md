**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 16 页**

## 主要结果

令 $p(g)$ 为范数不超过 $y$ 的本原整理想在普通理想类 $g$ 上的无权比例，$H$ 为范数不超过 $y$ 的素理想类生成的子群。给定文中形式的有效 Duke 等分布估计，在 $D^{1/2-\theta}\le y\le c_0\sqrt D$ 内有

$$
[G_D:H]-1\le h_D\sum_g p(g)^2-1
\le\frac{A\sqrt D}{y\log D}.
$$

于是对充分大的判别式，每个类可写成两个小理想类的乘积，每个因子的范数至多为 $C\sqrt D/\log D$。原来的覆盖、无权二阶矩和子群指数三稿共用同一普通类群对应。加权论证保留在附录。进一步的有限乘积结果见[锐阈值与混合](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/small-ideal-products/)。

## 适用范围与缺口

类群能由小理想生成或覆盖时，仍可能有许多非平凡理想类。未给出普遍可用的数值常数 C。

## 核查记录

无权方差和子群扫描各覆盖至 $D\le10^6$ 的 303,957 个域。另对 $D\le4096$ 的 1,247 个域做群律和有序对检查。

[二阶矩检查](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/unweighted-ideal-variance-checks.json) · [子群扫描](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/small-prime-subgroup-scan-1000000.json) · [覆盖样例](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/logarithmic-coverage-checks.json) · [无权统计代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_unweighted_ideal_variance.py)

**优先复核**　核查有效 Duke 估计的 Sobolev 范数、完整测地线族与普通类的重数、去掉双截断的误差、指标比较及张量展平的秩。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
