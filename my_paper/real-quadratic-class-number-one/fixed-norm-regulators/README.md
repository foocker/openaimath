**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 11 页**

## 主要结果

固定 $|g|\ge2$，取 $T<t\le2T$、$(t,g)=1$。令 $\gamma_t=(t+\sqrt{t^2-4g})/2$，$K_t=\mathbb Q(\gamma_t)$。对每个固定 $A>0$，除去 $O_{g,A}(T/(\log T)^A)$ 个参数，稿件得到极大整环的调节子下界

$$
R(K_t)\gg_{g,A}
 \frac{(\log T)^{5/2}\sqrt{\log_3 T}}{\log_2 T}.
$$

这里 $\log_j$ 表示迭代 $j$ 次自然对数。同一论证刻画低高度、小范数的代数整数，并控制普通类数的固定正实数阶矩。两篇原稿共用降高和行列式，计数部分保留两种证明。一般固定范数用结式限制素因子，正平方参数下的小非平方范数用平方筛，得到更强的高度范围。应用见[有界素数簇](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/odd-prime-clusters/)。

## 适用范围与缺口

例外集按参数 t 计数。非平方范数分支要推出更强调节子界，须另核对奇类数及参数条件。

## 核查记录

一般分支检查了 6,038 个带重数参数，其中 1,381 个给出非极大整环。平方筛分支另检查 7,000 个整环与 579 个素数对实例。

[一般固定范数](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/fixed-norm-order-checks.json) · [非平方范数](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/nonsquare-norm-checks.json) · [一般分支代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_fixed_norm_orders.py) · [平方筛分支代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_nonsquare_norms.py)

**优先复核**　先查原始整环与极大整环之间的导子损失，再查辅助多项式在固定素数上的赋值、零结式分支和平方筛的例外量。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
