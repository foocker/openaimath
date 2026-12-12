# 有界素数间隔给出的奇类数实二次域

**研究记录，待独立复核。** 目标是构造无穷多个普通类数为一的实二次域。下文证明一个较弱的计数结论。它同时控制普通类数的奇偶性和大小，但所得上界仍趋于无穷。本文不使用本项目其他候选论文的结论。

## 命题

存在绝对常数 $c,C>0$ 和有限集 $G\subset\{2,3,\ldots\}$，使得对任意 $\delta>0$ 和所有充分大的 $X$，至少有 $X^{1/2-\delta}$ 个不同的正基本判别式 $D\le X$ 满足以下条件。

- $D=pq$，其中 $p<q$ 都是模 $4$ 余 $3$ 的素数，且 $q-p=4g$，$g\in G$。
- 域 $\mathbb Q(\sqrt D)$ 的普通类数 $h_D$ 为奇数，且
$$
h_D\le C\frac{\sqrt D}{(\log D)^2(\log\log D)^c}.
$$

第一条还保证 $D$ 自身就是原题要求的无平方因子整数 $d$。因为 $G$ 有限，至少一个固定的 $g$ 在无穷多个域中出现。

[Bernardini 的定理 1.1](https://arxiv.org/abs/2506.21301)在另一族里得到上式中 $c=1$ 的界。这里的小正指数用于换取判别式恰为两个指定同余类型的大素数之积这一额外条件。本文没有核定此组合结论的文献优先权。

## 1. 两个相近素数与基本单位

记 $\epsilon>1$ 为基本单位，$R_D=\log\epsilon$。设 $q=p+4g$，$g\ge2$ 有界，$p,q\equiv3\pmod4$ 都是充分大的素数。先直接证明普通类数是奇数。

域中不存在范数为 $-1$ 的元素。否则清分母得互素整数三元组满足 $x^2+z^2=pq y^2$。模 $p$ 可知 $p\mid x,z$，再代回得 $p\mid y$，矛盾。故 $\epsilon$ 的范数为 $1$。

任意阶整除 $2$ 的理想类在共轭下不变，因而可写 $\bar{\mathfrak a}=(u)\mathfrak a$，其中 $N(u)=1$。取 $v=1+u$（若 $u=-1$ 则取 $v=\sqrt D$），则 $v/\bar v=u$，所以 $(v)\mathfrak a$ 在共轭下不变。按素理想分解，除去有理数主理想后，它只能是两个分歧素理想 $\mathfrak p,\mathfrak q$ 各取至多一次的乘积，而 $\mathfrak p\mathfrak q=(\sqrt D)$。

最后，$(1+\epsilon)$ 在共轭下不变，因为 $(1+\epsilon)/(1+\bar\epsilon)=\epsilon$。它不能是有理数主理想或其与 $(\sqrt D)$ 的乘积，否则 $1+\epsilon$ 等于有理数或有理数乘 $\sqrt D$ 再乘单位 $\pm\epsilon^m$，与共轭的比值为 $\pm\epsilon^{2m}$，矛盾。因此恰有一个分歧素理想在 $(1+\epsilon)$ 的分解中出现奇数次，这个素理想是主理想，另一个也随之为主理想。这就排除了所有非平凡二阶类。

取
$$
\gamma=\frac{p+q+2\sqrt D}{4}.
$$
它的迹是整数 $(p+q)/2$，范数是 $g^2$，所以 $\gamma$ 是代数整数。理想 $(\gamma)$ 与 $(\bar\gamma)$ 互素，因为公素理想既整除 $\gamma-\bar\gamma=\sqrt D$，又在 $g$ 之上，而 $(g,D)=1$。

令 $J=\lfloor\log D/(4\log g)\rfloor$。对 $1\le j\le J$ 及任意整数 $m$，$\beta=\gamma^j\epsilon^{-m}$ 是非有理代数整数。若为有理数，则其理想等于共轭理想，与上述互素性和 $g>1$ 矛盾。于是 $|\beta-\bar\beta|\ge\sqrt D$。置 $t=j\log(\gamma/g)-mR_D$，则

$$
\sqrt D\le|\beta|+|\bar\beta|
=g^j(e^t+e^{-t})\le 2D^{1/4}e^{|t|}.
$$

模 $R_D$ 的圆周上，$0,\log(\gamma/g),\ldots,J\log(\gamma/g)$ 任意两点的距离至少为 $(\log D)/4-\log2$。把相邻弧长相加得

$$
R_D\ge (J+1)\left(\frac{\log D}{4}-\log2\right)
\gg_G(\log D)^2.
\tag{1}
$$

还需要控制 $L(1,\chi_D)$。下文在筛选素数之前安排同余条件，使得无论哪些移位同时给出素数，所得二次特征在小素数上的加权和都偏负。

## 2. 让所有配对都满足同一个上界

固定足够大的偶数 $k$（取法见第 3 节）。设
$$
H_0=8\prod_{3\le \ell\le k,\ \ell\ {\rm prime}}\ell,
\qquad h_i=iH_0,\quad 1\le i\le k.
$$
此处 $h_i$ 表示移位。以后取 $G=\{(h_j-h_i)/4:i<j\}$。

给每个充分大的素数 $\ell$ 指定一个符号向量 $(s_1,\ldots,s_k)\in\{\pm1\}^k$。若 $\ell$ 大于所有移位差，则模 $\ell$ 可取一个剩余类 $b_\ell$，使
$$
\left(\frac{b_\ell+h_i}{\ell}\right)=s_i\qquad(1\le i\le k).
$$
事实上，把 $2^{-k}\prod_i(1+s_i(\frac{b+h_i}{\ell}))$ 对 $b\bmod\ell$ 求和。非空子集对应的多项式是互异一次因子的积，由 Weil 的二次特征和界，其贡献为 $O_k(\sqrt\ell)$。排除使某个一次因子为零的至多 $k$ 个剩余类，仍有 $\ell/2^k+O_k(\sqrt\ell)$ 个解。固定 $H>h_k$ 使上述结论在 $\ell>H$ 成立。

依次循环使用恰有 $k/2$ 个正号的全部向量。任意 $i\ne j$ 在一个周期内的 $s_i s_j$ 均值是 $-1/(k-1)$，因为 $(\sum_i s_i)^2=0$ 且各对下标对称。去均值后的周期序列部分和有界，对递减权重 $1/\ell$ 分部求和，再用素数 Mertens 定理，得到

$$
\sum_{H<\ell\le y}\frac{s_i(\ell)s_j(\ell)}{\ell}
=-\frac{\log\log y}{k-1}+O_k(1).
\tag{2}
$$

这里及以下 $\ell$ 总是素数。漏掉至多一个素数对右侧只产生有界误差。对 $3\le\ell\le H$ 只要求 $b_\ell+h_i$ 全部非零。若 $\ell\le k$，全部移位均为零模 $\ell$。若 $\ell>k$，至多排除 $k<\ell$ 个剩余类。

## 3. 大模数算术级数里的素数簇

这里详细核对两条外部定理的适用范围。取 [Maynard，定理 3.1](https://arxiv.org/abs/1405.2593) 的参数 $\alpha=1,\theta=1/4$，记其中的常数为 $C_M$。固定足够大的偶数 $k\ge C_M$，使 $(\log k)/(2C_M)\ge2$ 且 $\log k>2$。取 $A_0=200k^2+100$，在 [Banks、Freiberg 与 Maynard，以下记 BFM，引理 4.1 和定理 4.2](https://arxiv.org/abs/1404.5094) 中取对数节省指数 $A_0$，分布水平 $1/3$，再取充分小的固定参数 $\epsilon_0>0$。

令 $U=\sqrt X/4$，$y=\sqrt{\log U}$。先在 $U/2\le N\le3U$ 内统一可能的例外素数。BFM 引理 4.1 的参数为 $T=N^{2\epsilon_0}$，$P=T^{1/\log\log T}$。记该引理中可用的零点区域常数为 $c_*$，在定理 4.2 中使用 $c_*/4$。取 $T_*=(3U)^{2\epsilon_0}$，以常数 $c_*$ 在 $T_*$ 处定义例外素数 $B$（若无例外则为 $1$）。任何在 $N$ 处较窄区域内的例外零点都是实零点，导子和最大素因子条件在 $T_*$ 处仍成立。由于 $\log P(T_*)/\log P(T)=1+o(1)$ 一致成立，该零点落在 $T_*$ 处较宽的区域内。由唯一性，在所有 $N$ 处仅须排除同一个 $B$。若 $B>1$，则 $B\gg\log\log U$，故最终 $B>H$。

设
$$
W=4\prod_{\substack{3\le\ell\le y\\\ell\ne B}}\ell,
\qquad x=\lfloor U/W\rfloor .
$$
由中国剩余定理，取 $1\le b\le W$，满足 $b\equiv3\pmod4$ 和第 2 节的全部 $b\equiv b_\ell\pmod\ell$（$\ell\ne B$）。考虑
$$
L_i(n)=Wn+b+h_i,\qquad x\le n<2x .
$$
每个 $b+h_i$ 与 $W$ 互素。在不整除 $W$ 的素数处，至多 $k$ 个禁用剩余类不能覆盖整个剩余系（这类素数均大于 $k$）。故线性多项式组可容许。又 $W=\exp(O(y))=U^{o(1)}$，系数与 $B$ 均不超过 $x$。这里用到 $B\le T_*$ 且 $2\epsilon_0<1/2$。

### 核对分布假设

Maynard 的集合取所有正整数，素数集取所有素数。假设 1 的第一、三项由每个模 $r$ 的类中有 $x/r+O(1)$ 个整数立即得到。第二项需要平均控制多项式给出的素数。

记 $\psi(N;m,a)$ 为 von Mangoldt 函数在模 $m$ 的 $a$ 类中至 $N$ 的和。BFM 要求的公共平方自由因子取 $q_0=W/2$。有 $q_0<N^{\epsilon_0}$，且最大素因子至多 $y<N^{\epsilon_0/\log\log N}$。对 $r\le x^{1/4}$ 有 $Wr<N^{1/3}$。因此由 BFM 定理 4.2、素数定理以及 $\varphi(W/2)=\varphi(W)/2$，一致地有

$$
\sum_{\substack{r\le x^{1/4}\\(r,B)=1}}
\max_{(a,Wr)=1}\left|\psi(N;Wr,a)-\frac{N}{\varphi(Wr)}\right|
\ll \frac{U}{\varphi(W)(\log U)^{A_0}} .
\tag{3}
$$

把 BFM 原式中的 $\psi(N)$ 换为 $N$ 时，用到了
$\sum_{r\le x^{1/4}}1/\varphi(Wr)\ll (\log x)/\varphi(W)$。这个估计来自 $\varphi(Wr)\ge\varphi(W)\varphi(r)$ 及 $\sum_{r\le z}1/\varphi(r)\ll\log(2z)$。

固定 $i$，设 $I_i=[Wx+b+h_i,2Wx+b+h_i)$，$V_i=\int_{I_i}dt/\log t$。所有端点都在 $[U/2,3U]$ 内。去掉素数幂的总损失至多 $O(x^{1/4}\sqrt U\log^2 U)$，可吸收到 (3) 的右端。在 $I_i$ 上分部求和时，先对各模数的误差取绝对值并求和，再在积分中逐点使用 (3)，无需交换关于 $N$ 的上确界和模数求和。

记 $P_i(r,a)$ 为区间内 $n\equiv a\pmod r$ 且 $L_i(n)$ 为素数的个数，$P_i=P_i(1,0)$。条件 $n\equiv a\pmod r$ 恰对应 $I_i$ 中模 $Wr$ 的一个类 $Wa+b+h_i$，当 $(L_i(a),r)=1$ 时这个类可逆。故

$$
\sum_{\substack{r\le x^{1/4}\\(r,B)=1}}
\max_{(L_i(a),r)=1}
\left|P_i(r,a)-\frac{V_i}{\varphi(Wr)}\right|
\ll \frac{U}{\varphi(W)(\log U)^{A_0}}.
$$

由 $r=1$ 的项，$P_i\sim U/(\varphi(W)\log U)$。再用上述倒欧拉函数和的估计，把主项换为 $P_i\varphi(W)/\varphi(Wr)$ 至多多损失一个对数因子，仍满足 Maynard 假设 1 第二项要求的 $O(P_i/(\log x)^{100k^2})$。

### 从素数簇得到不同的域

因为 $\varphi(B)/B=1+o(1)$，$\log x\sim\log U$，所以
$$
\frac{\varphi(B)}{kB}\sum_i\frac{\varphi(W)}{W}P_i
\sim\frac{x}{\log x}.
$$
在 Maynard 定理 3.1 中取密度参数 $1/2$，得到 $\gg_k x/(\log x)^k$ 个 $n$，每个至少给出一对素数 $p=L_i(n)<q=L_j(n)$。每个 $n$ 取一对。由于 $W>h_k$，不同 $n$ 的移位区间不相交。由唯一因子分解，所得 $D=pq$ 两两不同，且 $D\asymp X$、$D\le X$。因而这些判别式的个数至少为 $X^{1/2-o(1)}$。

## 4. 控制 Euler 乘积并结束计数

由 [Lamzouri，命题 3.2](https://arxiv.org/abs/1501.01003)，取其中参数为 $4$，除去至多 $X^{1/4+o(1)}$ 个正基本判别式后，
$$
L(1,\chi_D)\ll\prod_{\ell\le(\log X)^4}
                     (1-\chi_D(\ell)/\ell)^{-1}.
$$
对留下的 $D=L_i(n)L_j(n)$，当 $H<\ell\le y$ 且 $\ell\ne B$ 时有 $\chi_D(\ell)=s_i(\ell)s_j(\ell)$。取对数，二次及更高次项总和有界。由 (2) 及 $\sum_{y<\ell\le(\log X)^4}1/\ell=O(1)$，得
$$
\log L(1,\chi_D)\le -\frac{\log\log y}{k-1}+O_k(1).
$$
注意 $\log y\asymp\log\log X$。于是
$$
L(1,\chi_D)\ll_k(\log\log X)^{-1/(k-1)} .
$$
例外数相对于第 3 节计数可忽略。代入普通类数公式 $2h_DR_D=\sqrt D\,L(1,\chi_D)$ 并使用 (1)，即得到命题，$c=1/(k-1)$。

## 5. 尚缺的下界

这里 $h_D$ 为奇数，故 $h_D=1$ 当且仅当 $R_D>\sqrt D\,L(1,\chi_D)/6$。这是因为 $h_D$ 若大于一，就至少为三。式 (1) 给出的是对数平方量级的下界，即使配合第 4 节的估计也不能证明有无穷多个域满足该严格不等式。
