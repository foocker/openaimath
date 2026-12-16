# 主分裂素数与下一步证明路线

**先看固定 3 的范数方程。** 无穷性只要求找到足够多互不相同的域。可以先把任务缩到一个判别式、一个素数、两个计数事件。若想推进独立的中间定理，优先复核五阶扭结均值，再检验它在变模数下的误差。

[强度排序](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/notes/2026-12-16-results-by-strength/) · [五分之一门槛稿](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/) · [复算说明](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/notes/2026-12-16-principal-prime-distribution/)

## 先分清三种样本

令 $D$ 为 $X<D\le2X$ 中的正基本判别式，$h_D$ 为普通类数，$R_D$ 为调节子。记 $\chi_D$ 为二次特征，$H_D=\sqrt D L(1,\chi_D)=2h_DR_D$。

- **混合族 $\mathcal E$** 要求 $D\equiv13,37\bmod60$。取素数 $D$，或 $D=rs$，其中 $X^{1/(1+e^2)}\le r<s$ 是两个模 4 余 3 的素数。类数为奇数，3 分裂、5 惰性。规模渐近于 $X/(4\log X)$。
- **筛选族 $\mathcal F$** 在 $\mathcal E$ 中再要求 $3\nmid h_D$。利用[三阶筛](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/coprime-to-six/)的估计，充分大时保留比例超过 65.01%。类数为 1 或至少为 5。
- **有界素数簇** 的 [原构造](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/odd-prime-clusters/) 可令位移差都被 3 和 5 整除。对相应的 $D=pq$，3 和 5 均分裂。这批域与 $\mathcal E$ 不相交。不能把 65.01% 的筛选比例搬过来。

## 一　数首次和第三次命中

对奇类数且 3 分裂的任意子族 $\mathcal B$，固定 $A>1$，从局部特征值计算

$$
\widehat H_D=\sqrt D\prod_{p\le(\log(2X))^A}
(1-\chi_D(p)/p)^{-1},\qquad b_D=\lfloor\widehat H_D/2\rfloor .
$$

令 $M_D$ 为正整数解 $|x^2-Dz^2|=12$ 且 $x<2^{b_D}$ 的个数。算的是满足范围的解数，每域最终只记一次。对 $D\ge513$，候选解来自 $\sqrt D$ 的连分数收敛分数或其两倍。

由 [Lamzouri 命题 3.2](https://arxiv.org/abs/1501.01003v2)，至多 $X^{1/A+o(1)}$ 个判别式例外。在其余判别式上，$b_D\log 2/H_D$ 一致趋于 $(\log 2)/2$，严格介于 $1/4$ 和 $1/2$。当 3 主分裂时，解数介于 $h_D$ 和 $2h_D$ 之间，否则为 0。奇性给出

$$
\#\{D\in\mathcal B:h_D=1\}
=\#\{D\in\mathcal B:M_D\ge1\}
-\#\{D\in\mathcal B:M_D\ge3\}+O(X^{1/A+o(1)}).
$$

**可检验的下一步**　先取 $A=3$。在无界多个尺度上证明右侧两个计数的差至少为 $X^{1/3+\eta}$ 的常数倍，某个固定 $\eta>0$ 即可。这个例外数低于素数簇的 $\sqrt X/(\log X)^C$ 规模。还没有得到命中下界。

为避免硬边界，可把首次命中的上限收紧到 $2^{\lfloor 2\widehat H_D/5\rfloor}$，把第三次的上限放宽到 $2^{\lfloor 2\widehat H_D/3\rfloor}$。两个指数乘 $\log 2/H_D$ 的极限仍在同一开区间。要求较小范围至少一次、较大范围至多两次，仍只损失同阶例外。这样给光滑截断留出了固定比例的余量。建议先估计这两个事件在同一判别式上的交集。

**有限检查**　取 $X=2^j$，$9\le j\le26$。混合族 1,857,957 个域有 1,423,999 个类数一。另一组 $D=p(p+120)$、$p\equiv3\bmod4$、两因子为素数的 304 个域中有 241 个类数一。两组的原始判据均与独立普通类数枚举一致。$D=10561$ 和 $46129$ 的类数都为 3，解数却分别是 0 和 4，因此仅检验存在解不够。区间扩大后的交集属于上面的推论，未把它算进本次原始试验。[逐区块结果](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/euler-three-checks.json)

## 二　从五阶扭结转到薄族

[均值稿](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/mean-real-quadratic-five-torsion/)在固定局部条件下给出候选均值 $6/5$。记 $J_5(D)=(|\operatorname{Cl}_D[5]|-1)/4$，即指数 5 子群数。平均目标是 $1/20$。先取 $D\equiv13,37\bmod60$ 的全部正基本判别式，不限制素因子个数，记作 $\mathcal A$。置

$$
 S(d)=\sum_{\substack{D\in\mathcal A\\d\mid D}}J_5(D),
 \qquad g(d)=\prod_{p\mid d}(p+1)^{-1}.
$$

[第 1.1 节的条件命题](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)只需均值稿的总量上界，再加以下**尚未证明**的平均余项条件。这里 $\omega(d)$ 为不同素因子数。

$$
\sum_{\substack{d\le X^\xi\\(d,30)=1}}
\mu^2(d)3^{\omega(d)}
\left|S(d)-g(d)S(1)\right|=o(X/\log X).
$$

取 $\xi=1/12$，Selberg 平方权重支撑到 $X^{1/24}$。混合族中的每个数均没有这么小的素因子。稿中的上界给出 $\mathcal E$ 上 $J_5$ 的均值至多 $1/(20\xi)+o(1)=0.6+o(1)$。三阶筛损失至多 $0.3495767714+o(1)$，所以至少约 5.04% 的类数与 30 互素。在这一子族上，非平凡类数至少为 7，主分裂比例的充分门槛可降至 $1/7$。

**先攻较弱的误差项**　证明实际筛权下的有符号余项有足够的上界即可。先在配对三次式计数中加入 $d\mid D$，逐步记录局部提升、频率分解和五次相位估计分别损失多少个 $d$ 的幂。固定模数的极限缺少这里所需的一致性。即使完成这一步，也还缺主分裂比例下界。

[混合族实算](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/screened-five-checks.json)中有 90,033 个类数被 5 整除，其中 13,433 个同时被 3 整除。共有 1,505,240 个类数与 30 互素。对全部 3,624 个 $25\mid h_D$ 的域重算五次幂，辨认出 130 个五秩至少为 2 的域。指数 5 子群总数为 90,683。这些判别式最大到 $2^{27}$，在这个尺度 $X^{1/12}$ 甚至小于 7，数据不能验证上述余项条件。

## 三　保留按有理素数去重的窗口

对 $q\in(Y,2Y]$ 的分裂素数，记总数为 $S_D$，主分裂者为 $P_D$。记 $F_D(a)$ 为有正解 $|x^2-Dz^2|=4q$ 且

$$
0<\log\frac{x+z\sqrt D}{2\sqrt q}<\frac{aH_D}{4}
$$

的不同分裂素数个数。同一域中，一个有理素数即使有多个解也只计一次。先看 $Y=X^{3/5}$。用稿中的角度分布估计，$\mathcal F$ 内类数一的比例满足

$$
\theta_{\mathcal F}=5\operatorname{Avg}_{D\in\mathcal F}
\frac{F_D(2/5)-F_D(1/5)}{S_D}+o(1).
$$

每域先取比值，分母为零时记零。若 $h_D\ge5$，较小窗口已经包含全部主分裂素数。因此只要某域增量为正，即可确认该域类数一。证明这类域无穷多就够了。正的平均上极限是更强的充分条件。

在 $X=2^{26}$ 的筛选族上，$P_D/S_D$ 逐域平均为 0.913647，$1/h_D$ 平均为 0.913731，五倍窗口增量为 0.901000，实际类数一比例为 0.900043。全部 18 个区块中增量判据漏掉 19 个类数一域，无假阳性。[区间核验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/window-interval-checks.json)

继续扩大固定幂高度的暴力搜索收益有限。[多项式高度稿](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/principal-primes-polynomial-height/)给出其可见比例趋于零的估计。[短对数区间稿](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/prime-ideal-intervals/)控制的是典型域的相对误差，不能单独给出所需的全族平均正下界。原问题仍未解决。
