**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 6 页**

## 主要结果

在有限奇阶阿贝尔群 $G$ 上取对称分布 $p$，要求 $p(0)>0$。记 $V=|G|\sum_g p(g)^2-1$。当群阶的素因子都不小于素数 $\ell\ge5$ 时，支撑集的六重和覆盖全群的充分条件是

$$
V<\min\{\ell-1,\ 5-6/(q+1)\}.
$$

$q$ 为最小的满足 $q\ge15$、$q\equiv5\bmod12$ 且没有小于 $\ell$ 的素因子的整数。取 $\ell=5,7,19$，阈值依次为 $4,14/3,24/5$。严格不等号不能普遍放宽。文章还给出一般因子数的有限剩余类公式、渐近式及卷积混合界。

## 适用范围与缺口

锐性例子来自有限群。转到类群要用[无权方差估计](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/logarithmic-small-ideals/)及相应的类数素因子条件。不能据此断言存在无穷多满足这些条件的域。

## 核查记录

两种精确算法对比 2,544 组参数，结果一致，另查 2,491 个循环群见证。对 $100\le D\le100000$ 的 30,364 个域，10,053 个类数一，34 个非平凡适用类群全部通过六重覆盖检验。

[一般阈值](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/product-threshold-checks.json) · [阈值代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_product_thresholds.py) · [算术检验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/rough-quotient-class-group-checks.json) · [卷积检查](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/small-ideal-product-checks.json)

**优先复核**　核查 Kneser 稳定子取商后支撑的奇偶性、最小剩余类算法、严格阈值与循环群等号例子。对算术推论另查归一化和截止常数。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
