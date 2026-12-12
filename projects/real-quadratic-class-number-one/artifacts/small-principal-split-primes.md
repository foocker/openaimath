# 变化的实二次域中，小分裂素数有多少是主的

**研究推论，待独立复核。** 固定实二次域后，主分裂素数在分裂素数中的相对密度 $1/h$ 是 Hilbert 类域的 Chebotarev 密度定理的直接推论。本文让域随 $X$ 变化，只数一个对数幂区间内的素数。结论可由已有的大筛定理推出。这里给出适用于本问题的证明，不主张文献首创性。

## 结论

设 $1<D\le X$ 为正基本判别式，$K_D=\mathbb Q(\sqrt D)$，$G_D$ 为极大整环的普通理想类群，$h_D=|G_D|$。令 $L=\log X$，$Y=L^A$，$P=\pi(2Y)-\pi(Y)$。只计 $Y<p\le 2Y$ 内的有理素数。记

- $S_D$ 为在 $K_D$ 中分裂的素数个数。
- $S_D(H)$ 为其中一个上方素理想的类属于子群 $H\le G_D$ 的素数个数。两个类互逆，故选哪一个都一样。
- $P_D=S_D(\{1\})$ 为主分裂素数个数。

固定 $0<\delta<1$、$\beta>0$，要求
$$
A>(1+2\beta)\frac{2+\delta}{\delta}.
\tag{1}
$$
除去 $O_{A,\delta,\beta}(X^\delta)$ 个判别式，其余各域同时满足
$$
S_D=\frac P2+O(PL^{-\beta}),\qquad
S_D(H)=\frac{S_D(HG_D^2)}{[HG_D^2:H]}+O(PL^{-\beta})
\quad(H\le G_D).
\tag{2}
$$
这里 $G_D^2$ 为所有平方组成的子群。若 $[G_D:H]$ 为奇数，则 $HG_D^2=G_D$。特别地，当 $h_D$ 为奇数时，
$$
\frac{P_D}{S_D}=\frac1{h_D}+O(L^{-\beta}).
\tag{3}
$$
误差是**加性误差**。当 $h_D$ 很大时，式 (3) 容许 $P_D=0$。

例如取 $A=8,\ \delta=2/5,\ \beta=1/8$，式 (1) 的右端为 $15/2$。对充分大的 $X$，在例外集外的奇类数域中，
$$
h_D=1\quad\Longleftrightarrow\quad 2P_D>S_D.
\tag{4}
$$
因为 $h_D=1$ 时所有分裂素数都是主的，而更大的奇类数至少为三。式 (2) 还说明，对例外集外的每个域，这些分裂素理想的类生成 $G_D$ 的最大奇阶商。否则这些类都在某个奇素数指数的子群中，与 (2) 矛盾。

## 怎样预先检查奇偶性

对任意正基本判别式 $D>1$，有
$$
2\mid h_D
\quad\Longleftrightarrow\quad
D=D_1D_2\text{，其中 }D_1,D_2>1\text{ 均为正基本判别式}.
\tag{P}
$$
这是普通类群的二次属论。以下证明同时处理偶判别式。

若 $2\mid h_D$，普通 Hilbert 类域中有一个在 $K_D$ 上二次的子扩张 $E$。它在有限处未分歧且所有实处完全分裂。共轭在普通理想类群上作用为取逆，因此保持对应的指数二子群，故 $E/\mathbb Q$ 是四次 Galois 扩张。它不可能为循环扩张。事实上，在任一 $p\mid D$ 处，惯性群的阶为二，并且在 $\operatorname{Gal}(K_D/\mathbb Q)$ 中的像非平凡。四阶循环群的唯一二阶子群却在这个映射的核中。所以 $E$ 是全实双二次域。记另两个二次子域的判别式为 $D_1,D_2$，由导子判别式公式和判别式的塔公式，
$$
D D_1D_2=\operatorname{disc}(E)=D^2 .
$$

反之，若有这样的分解，则 $D_1,D_2$ 必互素，因为正基本判别式的奇素因子只出现一次，且两个偶基本判别式之积被 $16$ 整除。相应的全实双二次合成域包含 $K_D$。上式说明它在 $K_D$ 上的相对判别式范数为一，故为普通 Hilbert 类域中的二次扩张，得 $2\mid h_D$。

因此对任意正基本判别式，先排除 (P) 右边的情形，再检查 $2P_D>S_D$，两步都通过就判为类数一。对充分大的 $X$，误判总数为 $O(X^{2/5})$。判断分裂素理想是否为主仍是实质性的计算步骤。这里没有给出关于输入位数的多项式时间算法。

## 1. 把问题化为每个域的一条特征和

设 $\psi$ 为 $G_D$ 的复特征。由类域论把它视为 $K_D$ 上的一维 Artin 特征，在所有有限处未分歧。若 $\psi^2\ne1$，取
$$
\rho_{D,\psi}=\operatorname{Ind}_{K_D}^{\mathbb Q}\psi .
$$
共轭把理想类送到其逆，因为 $\mathfrak a\bar{\mathfrak a}$ 是主理想。因此 $\psi$ 和共轭特征 $\psi^{-1}$ 不同，由指数二的诱导判据，$\rho_{D,\psi}$ 不可约。导子诱导公式给出算术导子 $D\,N\mathfrak f_\psi=D$。所以不同判别式给出的表示必不等价。固定 $D$ 时 $\psi$ 与 $\psi^{-1}$ 会给出同一表示，下文只从每个例外域中选一条特征。

记 $\lambda_\rho(n)$ 为 Artin $L$ 函数的第 $n$ 个 Dirichlet 系数。在 $p\nmid D$ 处，
$$
\lambda_{\rho_{D,\psi}}(p)=
\begin{cases}
\psi([\mathfrak p])+\psi([\mathfrak p])^{-1}, & p=\mathfrak p\bar{\mathfrak p}\text{ 分裂},\\
0, & p\text{ 惰性}.
\end{cases}
$$
在分歧处使用惯性不变子空间上的迹，绝对值至多二。这样的素数至多 $\log X/\log 2$ 个，由 (1) 和素数定理，总影响为 $o(PL^{-\beta})$。

下两节证明，除去 $O(X^\delta)$ 个域后，同时有
$$
\left|\sum_{Y<p\le2Y}\chi_D(p)\right|\ll PL^{-\beta},
\qquad
\max_{\psi^2\ne1}
\left|\sum_{Y<p\le2Y}\lambda_{\rho_{D,\psi}}(p)\right|\ll PL^{-\beta}.
\tag{5}
$$
这里 $\chi_D=(D/\cdot)$，空的最大值取零。第一式立即给出 $S_D$ 的估计。

为推出第二个计数公式，令 $G=G_D$，$H^\perp$ 为在 $H$ 上取一的特征群。记 $T_\psi$ 为对区间内分裂素数求和的 $\psi([\mathfrak p])+\psi([\mathfrak p])^{-1}$ 之和。正交关系给出
$$
2S_D(H)=\frac1{[G:H]}\sum_{\psi\in H^\perp} T_\psi .
$$
其中 $\psi^2=1$ 的部分恰是 $(HG^2)^\perp$，贡献为 $2S_D(HG^2)/[HG^2:H]$。其余各项应用 (5)。归一化的分母抵消了特征数，误差与 $h_D$ 和 $H$ 无关。这证明了从 (5) 到 (2) 的推导。

## 2. 所需的大筛不等式

设 $\mathcal F$ 由 $M$ 个不同判别式各选一个上述二维表示组成，或者由 $M$ 个不同的 $\chi_D$ 组成。对任意 $\epsilon>0$ 及支撑于 $n\le N$ 的无平方因子整数的复数列 $a_n$，有
$$
\sum_{\rho\in\mathcal F}
\left|\sum_n a_n\lambda_\rho(n)\right|^2
\ll_\epsilon (NX)^\epsilon (N+X^2M)\sum_n |a_n|^2 .
\tag{6}
$$

可以直接使用 [Pascadi 与 Thorner，定理 1.1](https://arxiv.org/abs/2508.14888v3)。二维情形由二次扩张的自守诱导得到尖点表示，因 $\psi\ne\psi^{-1}$。无穷处参数有界，解析导子 $\ll X$。一维情形也可直接用经典乘法大筛。下面用 Artin 表示重证本处所需的 (6)，以核对分歧处和导子依赖。

### 素数处的矩阵

把有限族中所有表示提到同一个有限 Galois 群上。用 $K_n$ 表示矩阵，其 $(\rho,\tau)$ 元是 $L(s,\rho\otimes\bar\tau)$ 的第 $n$ 个 Dirichlet 系数。对每个素数 $p$，取惯性群 $I$ 和 Frobenius 的一个提升 $F$。令 $v(g)=(\operatorname{tr}\rho(g))_{\rho\in\mathcal F}$，则局部对数级数在 $p^{-ms}$ 处的系数矩阵为
$$
B_m=\frac{1}{m|I|}\sum_{\sigma\in I}
v(F^m\sigma)v(F^m\sigma)^* .
$$
这是因为 $|I|^{-1}\sum_{\sigma\in I}\sigma$ 在每个表示中投影到惯性不变空间。于是每个 $B_m$ 都半正定。逐项对局部对数级数取指数，按 Schur 乘积定理，$K_{p^j}$ 都半正定。由乘法性，所有 $K_n$ 也都半正定。

写 $u_n=(\lambda_\rho(n))_\rho$。由于 $u_p$ 是 $v(F\sigma)$ 在 $\sigma\in I$ 上的平均，协方差矩阵 $K_p-u_pu_p^*=B_1-u_pu_p^*$ 半正定。再用 Schur 乘积定理，对所有无平方因子 $n$ 都有 $K_n\succeq u_nu_n^*$。这里没有删去任何依赖于 $\rho$ 的素数。

### 平滑求和

对任意复向量 $z$，上面的矩阵不等式给出
$$
\sum_{\substack{n\le N\\n\text{ 无平方因子}}}|z^*u_n|^2
\le e\,z^*\left(\sum_{n\ge1}e^{-n/N}K_n\right)z .
$$
右侧矩阵的对角元为 $O(N\log^3(2N))$，因为每个局部根的绝对值至多为一，系数逐项由四重除数函数控制。

若 $\rho\ne\tau$，则 $L(s,\rho\otimes\bar\tau)$ 整。对一维表示，这是非平凡 Dirichlet 特征的 $L$ 函数。对二维表示，两个不同二次域的合成域 $E$ 为双二次域。由 Mackey 公式，张量积是从 $E$ 诱导的一维特征，该特征为两个原特征限制到 $E$ 后的商。它不可能平凡，否则由 Frobenius 互反律张量积含平凡表示，与 $\rho,\tau$ 不等价矛盾。故所得函数为非平凡有限阶 Hecke 特征的 $L$ 函数。限制到 $E$ 仍在所有有限处未分歧，故导子为 $|\operatorname{disc} E|\le D_\rho^2D_\tau^2\le X^4$。这里用了合成域的判别式整除两域整基乘积所张成的阶的判别式。

对非对角元用 Mellin 反演，
$$
\sum_{n\ge1}e^{-n/N}K_n(\rho,\tau)
=\frac1{2\pi i}\int_{(2)}
\Gamma(s)N^s L(s,\rho\otimes\bar\tau)\,ds.
$$
移线到 $\Re s=\eta$，其中 $0<\eta<1/2$。由次数至多四的标准凸性界，$L$ 函数在此线上为 $O_\eta(X^{2+4\eta}(1+|\Im s|)^C)$，可参见 [Lemke Oliver 与 Smith，第 4 节](https://arxiv.org/abs/2405.08383)。$\Gamma$ 函数的指数衰减使积分为 $O_\eta(N^\eta X^{2+4\eta})$。取足够小的 $\eta$，用 $(\sum|z_\rho|)^2\le M\sum|z_\rho|^2$，得到 (6) 的对偶形式，因而得到 (6)。

## 3. 用互异素数的乘积放大偏差

设 $a_p$ 是区间内满足 $|a_p|\le2$ 的复数，$T=|\sum_p a_p|$。记 $e_j$ 为这些数的第 $j$ 个初等对称函数，$e_0=1$。若 $T^2\ge32kP$，则
$$
|e_k|\ge \frac{(T/2)^k}{k!}.
\tag{7}
$$
事实上，归纳证明 $|e_j|\ge T|e_{j-1}|/(2j)$。由 Newton 恒等式，
$$
j e_j=e_{j-1}\sum_p a_p+
\sum_{i=2}^j(-1)^{i-1}e_{j-i}\sum_p a_p^i .
$$
第二项的绝对值除以 $|e_{j-1}|$ 后，由归纳假设至多为
$$
P\sum_{i=2}^j 2^i(2k/T)^{i-1}
\le 16Pk/T\le T/2 .
$$
这里 $T\le2P$ 和 $T^2\ge32kP$ 保证 $4k/T\le1/4$。这就证明了 (7)。采用初等对称函数使每个乘积只含互异素数，不需要错误地假设 $\lambda_\rho(p^j)=\lambda_\rho(p)^j$。

分别考虑 (5) 的两种表示。若至少有 $M=\lceil X^\delta\rceil$ 个域存在绝对值大于 $PL^{-\beta}$ 的和，选出其中 $M$ 个，每域只选一个违反此界的表示。令
$$
k=\left\lceil\frac{(2+\delta)\log X}{\log(2Y)}\right\rceil,
\qquad N=(2Y)^k=X^{2+\delta+o(1)} .
$$
由 $P\sim Y/\log Y$ 和 (1)，有 $PL^{-2\beta}/k\to\infty$，故可对 $a_p=\lambda_\rho(p)$ 应用 (7)。

在 (6) 中取系数为区间内 $k$ 个互异素数之积的示性函数。其平方和为 $\binom Pk\le P^k/k!$，而内层和正是 $e_k$。因为 $X^2M\ll N$，得到
$$
M\frac{(PL^{-\beta}/2)^{2k}}{(k!)^2}
\ll_\epsilon (NX)^\epsilon N\frac{P^k}{k!}.
$$
由 $k!\le k^k$，
$$
M\ll_\epsilon (NX)^\epsilon
\left(\frac{8YkL^{2\beta}}{P}\right)^k
=X^{(3+\delta)\epsilon+(2+\delta)(1+2\beta)/A+o(1)} .
$$
最后一步用了 $Yk/P\asymp L$ 和 $k\sim(2+\delta)L/(A\log L)$。由 (1) 可取充分小的固定 $\epsilon>0$ 使指数严格小于 $\delta$，矛盾。这就证明了 (5) 及结论。

## 数值复核

在仓库根目录运行下列命令，需要 Python 3.10 或更高版本和 python-flint。

~~~sh
python -B projects/real-quadratic-class-number-one/artifacts/check_split_primes.py
~~~

脚本通过约化二次无理数的连分数周期计算普通类数，另用两步判据进行比较。

- 奇偶性检查覆盖 $D\le32768$ 的全部 9957 个域，与周期计数全部相符。其中 4455 个类数为奇数，5502 个为偶数。
- 素数检查取 $X=512$，此时区间为 $2293737<p\le4587475$，共 152548 个素数。对通过奇偶性检查的 105 个域逐个计算，98 个域类数为一，另有 6 个类数为三、1 个类数为五。此范围内多数判据没有误报或漏判。

对分裂的奇素数 $p$，选 $b^2\equiv D\pmod{4p}$。以 $p$ 和 $(b+\sqrt D)/2$ 为基的理想范数为 $p$。对两基元素之比作连分数变换，直至落入约化周期。普通理想类对应 $\mathrm{GL}_2(\mathbb Z)$ 等价类，故落到主理想的周期就等价于该素理想为主。[Reiter 的引理 1.2](https://doi.org/10.18910/7183) 也给出了这一对应。脚本使用一组根计算，并且对每个域的前 20 个分裂素数同时检查另一组根。

| $D$ | $h_D$ | $S_D$ | $P_D$ | $P_D/S_D$ |
| ---: | ---: | ---: | ---: | ---: |
| 229 | 3 | 76425 | 25477 | 0.3334 |
| 401 | 5 | 76353 | 15199 | 0.1991 |

这些数据只检验了有限范围的实现，无法验证例外集的渐近阶或原题的无穷性。

## 4. 包括偶类数的估计

保留 $A=8$。对任意固定的 $B,C>0$，除去
$O_{B,C}(X/(\log\log X)^C)$ 个判别式后，对所有子群 $H\le G_D$ 同时有
$$
\frac{S_D(H)}{S_D}=\frac1{[G_D:H]}+O_{B,C}((\log\log X)^{-B}).
\tag{8}
$$
特别地，在这个较大的例外集之外，区间内分裂素理想的类生成整个普通类群。取 $H$ 为它们生成的子群，则左边等于一，故充分大的 $X$ 下 $[G_D:H]=1$。

**二次特征的重复。** 由 (5)，只须补上非平凡的二次类群特征。由 (P) 的证明，其对应扩张 $E$ 给出 $D=D_1D_2$。二维诱导表示分解为 $\chi_{D_1}\oplus\chi_{D_2}$，因为双二次群的两个相应特征限制到 $\operatorname{Gal}(E/K_D)$ 都是非平凡特征。故
$$
T_\psi=\sum_{Y<p\le2Y}\big(\chi_{D_1}(p)+\chi_{D_2}(p)\big)+O(\log X).
$$
一个固定的判别式 $q$ 可以出现在至多 $X/q$ 个 $D$ 中。只要证明对 $V=\log Y$ 有
$$
\sum_{\substack{1<q\le X\\ q\text{ 正基本判别式}\\
|\sum_{Y<p\le2Y}\chi_q(p)|>PV^{-B}}}\frac1q
\ll_{B,C} V^{-C},
\tag{9}
$$
就能合并所有例外，重复第 1 节的正交性计算得到 (8)。

**小导子。** 对 $1<q\le Y^{1/3}$，把特征和按可逆剩余类拆开。每类减去 $P/\varphi(q)$ 后主项抵消，因此
$$
\frac1q\left|\sum_{Y<p\le2Y}\chi_q(p)\right|
\le\max_{(a,q)=1}
\left|\pi(2Y;q,a)-\pi(Y;q,a)-\frac P{\varphi(q)}\right|.
$$
由 Bombieri–Vinogradov 定理的素数计数形式，对这些模数求和后右端为 $O_{J}(Y V^{-J})$，其中 $J$ 可任意大。取 $J>B+C+2$，除以 $PV^{-B}$ 即得所需估计。

**较大导子。** 对 $Y^{1/3}\le U\le X$，考虑 $U<q\le2U$。令
$$
j=\left\lceil\frac{2\log(2U)}{\log(2Y)}\right\rceil,\qquad N_0=(2Y)^j.
$$
使用经典乘法大筛，对每个本原特征的素数和取 $j$ 次幂。这里是 Dirichlet 特征，完全乘法性允许重复素数。各整数的有序分解数至多为 $j!$，总和为 $P^j$，故这些系数的平方和至多为 $j!P^j$。设 $M_U$ 为区间内超过 (9) 门槛的判别式数，则
$$
M_U(P V^{-B})^{2j}
\ll (N_0+4U^2)j!P^j,\qquad
M_U\ll (c_0 jV^{2B+1})^j .
$$
其中 $c_0$ 为绝对常数。由 $U\ge Y^{1/3}$ 得 $j\le5\log(2U)/\log Y$。又 $U\le X$，故 $\log j\le\log\log X+O(1)=V/8+O(1)$。于是 $M_U\ll_B U^{5/8+o(1)}\ll_B U^{3/4}$，其中 $o(1)$ 在上述范围内一致。按倍增区间累加 $M_U/U$，结果 $\ll_B Y^{-1/12}$。这证明了 (9)。

这个论证容许例外数为 $X/(\log\log X)^C$。对只有约 $X^{1/2}$ 个域的子族，要用 (2) 或 (3) 中较小的例外集，不能直接套用 (8)。

### 为什么偶类数情形更难

假设对某个固定 $0<\eta<1$，把“区间内的分裂素理想生成整个类群”的例外数压到 $O(X^{1-\eta})$。那么对每个充分大的正基本判别式 $q$，必有
$$
p\ll_\eta(\log q)^8,\qquad \chi_q(p)=-1
$$
的素数 $p$。这是关于**每个**二次特征的小素数结论。

事实上，取 $X=q^{2/\eta}$。让 $r$ 遍历 $(X/(2q),X/q]$ 中模四余一的素数，则 $r>q$，且 $D=qr$ 是正基本判别式。由算术级数素数定理，这样的域数
$$
\gg_\eta \frac X{q\log X}=\frac{X^{1-\eta/2}}{\log X}
$$
超过假设的例外数。选一个生成结论成立的域。分解 $D=qr$ 给出非平凡二次类群特征。它在分裂素数 $p$ 上方的值为 $\chi_q(p)$，由生成性至少有一次取 $-1$。此时 $p\le2(\log X)^8=2(2/\eta)^8(\log q)^8$。奇类数情形没有这个障碍，因为这种非平凡二次类群特征不存在。

## 5. 与原题的距离和文献判断

固定 $A=8,\ \delta=2/5,\ \beta=1/8$。设 $\mathcal B(X)$ 是任意选取的奇类数域子族，判别式不超过 $X$。由 (4)，
$$
\left|\#\{D\in\mathcal B(X):h_D=1\}
-\#\{D\in\mathcal B(X):2P_D>S_D\}\right|
\ll X^{2/5}.
$$
若在无界的一列 $X$ 上，第二个计数除以 $X^{2/5}$ 趋于无穷，就可推出原题。即使有 $X^{1/2-o(1)}$ 个奇类数域可供选取，也还需要对其中通过测试的域数给出下界。已知一两个固定素数是主分裂素数，无法给出这个下界。

还可把缺口写成一个平均值问题。设 $\mathcal B(X)$ 非空，$S_D=0$ 时约定 $f_D=0$，否则令 $f_D=P_D/S_D$。记 $\theta$ 为子族中类数一域的比例。对例外集外 $h_D>1$ 的域使用 $f_D\le 1/3+O(L^{-1/8})$，对其余域用 $f_D\le1$，得到
$$
\theta\ \ge\
\frac32\left(\frac1{|\mathcal B(X)|}\sum_{D\in\mathcal B(X)}f_D-\frac13\right)
-O\left(L^{-1/8}+\frac{X^{2/5}}{|\mathcal B(X)|}\right).
$$
因此在规模远大于 $X^{2/5}$ 的子族上，若能独立证明平均值的上极限大于 $1/3$，就得到无穷性。若事先已知子族中 $h_D$ 均与六互素，则可将 $1/3$ 换为 $1/5$，同时将 $3/2$ 换为 $5/4$。这两项下界目前都没有证明。

### 文献比较

- [Lemke Oliver 与 Smith](https://arxiv.org/abs/2405.08383) 的定理 1.9 控制次数有界的域，不能直接对次数随 $h_D$ 增长的 Hilbert 类域统一使用。其定理 5.6、推论 5.7 和注 5.8 按表示的维数和导子处理短和。取每域一个二维诱导特征，已可得到同类结论。按其推论中的参数，$M=X^{\delta+o(1)}$ 时，归一化偏差的上界为 $L^{1/2-A\delta/(4+4\delta)+o(1)}$。
- [Pascadi 与 Thorner](https://arxiv.org/abs/2508.14888v3) 的定理 1.1 给出本文所用的 (6)。上面的直接证明也使用其正半定矩阵思路。本文将这些方法应用到普通类群和子群的计数，尚未确认是否已有相同表述。
- [Jao、Miller 与 Venkatesan](https://arxiv.org/abs/0811.0647) 在广义 Riemann 假设下研究小素理想给出的类群扩张图。本文容许例外域，不使用该假设。

原问题的状态仍为未解决。
