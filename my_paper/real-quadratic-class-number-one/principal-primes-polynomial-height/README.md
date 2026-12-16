**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 13 页**

## 主要结果

在 $X<D\le2X$ 的奇正基本判别式中取典型的 $D$。对固定 $1/2<\alpha<1$ 和 $0<b<\alpha-1/2$，考察 $(X^\alpha,2X^\alpha]$ 内的分裂素数 $q$。若 $|x^2-Dz^2|=4q$ 有正整数解且 $z\le X^b$，将该素数计一次。所得比例为

$$
(4b+o(1))\frac{\log X}{\sqrt D\,L(1,\chi_D)}.
$$

把高度放宽到任一固定正幂时，另一个格点筛给出相同的数量级。这说明继续提高固定的多项式次数，仍只能看到分裂素数中趋于零的比例。

## 适用范围与缺口

这里的奇数条件加在判别式上。观察到的素数是主分裂素数的一部分，不能用该上界限制全部主分裂素数。

## 核查记录

取 $\alpha=7/8,b=1/3$，逐域对两种符号去重。1,857,957 个域共 682,049,359 个正解，得到 681,945,892 个域与素数的组合，去掉 103,467 次重复。最大区块的归一化观测为 0.951004，积分主项约为 0.951207。

[去重结果](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/extended-prime-norm-checks.json) · [积分主项区间](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/short-main-term-intervals.json) · [去重复核脚本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_extended_prime_norms.py) · [区间计算](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/certify_short_main.py)

**优先复核**　核对局部范数密度、双曲线截断、两种符号和多个生成元间的重复，以及从一般奇判别式到指定子族时例外量是否足够。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
