# 2026 年 12 月 16 日 · 近平方判别式的调节子

[非平方范数稿 PDF](../artifacts/nonsquare-norms-near-a-square.pdf) · [TeX](../artifacts/nonsquare-norms-near-a-square.tex) · [固定范数一般稿 PDF](../artifacts/units-in-quadratic-orders-of-fixed-norm.pdf) · [TeX](../artifacts/units-in-quadratic-orders-of-fixed-norm.tex)

两份研究稿分别处理非平方范数和全部范数。以下 $\log_j$ 表示 $j$ 层自然对数，$L=\log T$。所有类数均为普通类数。

## 一、用于原题的奇类数上界

固定 $\varepsilon\in(0,1)$。对充分大的 $X$，存在至少 $\sqrt X/(\log X)^C$ 个不同的正基本判别式 $X<D\le2X$，其中 $D=pq,\ p,q\equiv3\bmod4$ 为相距有界的素数，并且

$$
 \boxed{h_D\text{ 为奇数},\qquad
 h_D\ll_\varepsilon
 \frac{\sqrt D\,\sqrt{\log_2D}}
 {(\log D)^{5/2}(\log_3D)^{1-\varepsilon}}.}
$$
可以同时要求固定大小的两组素数的所有交叉乘积都满足此结论。这里和下文的量词均指固定参数后对充分大的尺度成立。对任何固定 $\delta>0$，这给出无穷多个奇类数满足 $h_D\ll_\delta\sqrt D/(\log D)^{5/2-\delta}$ 的域。

令 $g=|p-q|/4,\ t=(p+q)/2$，则 $D=t^2-4g^2$。在 [有界素数簇的构造](2026-12-16-odd-class-numbers-from-prime-clusters.md) 中给所有移位的公差多乘一个大于移位个数的固定素数，保证所有可能的 $g$ 都非平方且仅取有限多个值。由普通类数的奇性，范数为 $g$ 的理想 $J=(g,(t+\sqrt D)/2)$ 是主理想。

非平方范数稿的核心定理给出，固定 $g\ge2$，对 $(t,g)=1,\ T<t\le2T$，任给常数 $A,B>0$，除去 $O_{g,A,B}(T/L^A)$ 个参数，整环

$$
 \mathbb Z[(t+\sqrt{t^2-4g^2})/2]
$$
中每个绝对范数不超过 $L^B$、带符号范数非平方的元素 $\alpha$，都满足

$$
 \left|\tfrac12\log|\alpha/\bar\alpha|\right|
 \gg_{g,A,B} L^{5/2}/\sqrt{\log L}.
$$
对 $J$ 的生成元乘以适当单位，便得到 $R_D\gg_{g,A}L^{5/2}/\sqrt{\log L}$。取 $A$ 超过筛法计数的损失指数，各间隔对应的例外不足以消掉素数簇。配合 $L(1,\chi_D)\ll(\log_3D)^{-1+\varepsilon}$ 得到方框中的上界。

## 二、覆盖包括偶类数在内的所有固定范数族

固定一个整数 $a$，$|a|\ge2$。一般稿把这个参数写作 $g$，此处用 $a$ 以区别第一份稿的素数间隔。令

$$
 D_t=t^2-4a,\qquad \gamma_t=(t+\sqrt{D_t})/2,\qquad K_t=\mathbb Q(\sqrt{D_t}).
$$
对 $T<t\le 2T,\ (t,a)=1$，任给 $A,B>0$，除去 $O_{a,A,B}(T/L^A)$ 个参数，最大整环中每个满足

$$
 0<|N\alpha|\le L^B,\qquad
 \left|\tfrac12\log|\alpha/\bar\alpha|\right|
 \le c_{a,A,B}\frac{L^{5/2}\sqrt{\log\log L}}{\log L}
$$
的元素都属于 $\mathbb Q^\times\gamma_t^{\mathbb Z}$。这个集合中的单位只有 $\pm1$，因而

$$
 R(K_t)\gg_{a,A}\frac{(\log T)^{5/2}\sqrt{\log_3 T}}{\log_2 T}.
$$
这里不需要 $D_t$ 为基本判别式，也不限制类数的奇偶性。对每个固定实数 $k>0$ 得到
$$
 \sum_{\substack{T<t\le2T\$t,a)=1}} h(K_t)^k
 \ll_{a,k} T\left(\frac{T\log_2 T}{(\log T)^{5/2}\sqrt{\log_3 T}}\right)^k .
$$
一个域在此范围最多重复 $O_a(1)$ 次。这个结论来自该域范数为 $|a|$ 的理想个数有界，而同一理想的生成元相差单位。

## 三、行列式、平方筛与素因子限制

第一份研究稿取 $a=g^2$，一般稿允许正负 $a$。二者共有的第一步为以下整数归约。取 $u(\alpha)=\tfrac12\log|\alpha/\bar\alpha|$，控制 $|u|\le KL^2$。先在 $\mathbb Z[\gamma_t]$ 中将元素按需共轭，再乘上 $\gamma_t^j$，使 $0\le u(\alpha\gamma_t^j)<u(\gamma_t)$。写 $\alpha\gamma_t^j=c(x+y\gamma_t)$，其中 $(x,y)=1$，则

$$
 x^2+txy+ay^2=C,\qquad C=(N\alpha)a^j/c^2,\qquad
 |xy|\ll_a |C|/T,\qquad c\mid|N\alpha|.
$$
关键是乘积大小节省了一个完整的 $T$ 因子。

把 $t$ 按模 $M=|a|^r$ 分组，取行向量 $(x,xt,\ldots,xt^d,y,yt,\ldots,yt^d)$。在 $a$ 的每个素因子处，$x/y$ 接近二次方程的一个单根。将其展开为局部幂级数，行列式的整除量由两排权重给出。设 $H=|a|^j$，非零行列式至少满足

$$
 \log|\det|\ge d(d+1)\log M
  +(d+1)(\log H-\log|N\alpha|)
  -\frac{(\log H)^2}{4\log M}.
$$
比较实绝对值上界，取 $d\asymp_a K^2$，$\log(T/M)\asymp_a L/d$，迫使行列式为零。该思路受 [Diao 的行列式与平方筛](https://arxiv.org/abs/2610.28001v1) 启发。这里的大整除量来自固定范数的素因子。

每条辅助曲线写成 $xF(t)+yG(t)=0$。令 $P=G^2-tFG+aF^2$，有 $P(t)=Cw^2$。

- 非平方范数稿中，消去公因子后在 $t=2g$ 处有 $P=(G-gF)^2$。若该值不为零，则 $CP$ 取非平方值；若为零，则是单根。因此 $CP$ 不可能为平方多项式，可以用一元平方筛。
- 一般稿允许 $C$ 为平方。此时 $w$ 必须整除固定的结式。非恒定 $P$ 的值只允许有给定集合内的素因子。用每个素数处随机选择一个代数根的办法，将高次多项式的整除条件化为单个剩余类，避免逐素数重复损失次数因子。若 $P$ 为常数，代入 $t=z+a/z$，所得 Laurent 多项式是单位，故原元素属于 $\mathbb Q^\times\gamma_t^{\mathbb Z}$。

## 四、有限验证和剩余问题

在 artifacts 目录运行

~~~powershell
python -B check_nonsquare_norms.py --range 1500 --primes 4200 --max-g 32 --output nonsquare-norm-checks.json
python -B check_fixed_norm_orders.py --T 768 --output fixed-norm-order-checks.json
~~~

[非平方范数程序](../artifacts/check_nonsquare_norms.py) 的 [输出](../artifacts/nonsquare-norm-checks.json) 包含 7,000 个整环、34,887 次归约、579 个额外的有界间隔域、1,296 个用局部同余条件生成的非零行列式、1,944 次局部赋值比较和 312,480 次多项式专门化。152 次局部赋值比较达到整数权重下界。

[一般稿程序](../artifacts/check_fixed_norm_orders.py) 的 [输出](../artifacts/fixed-norm-order-checks.json) 包含 6,038 组参数，其中 1,381 个非极大整环，3,213 个偶类数样本。另做了 30,190 次归约、42,960 次结式与范数比较、21,735 次分数赋值和 2,028 次整数根赋值检验。检验均为有限整数或有理数运算。

**原题仍未解决。** 即使在第一部分的奇类数族，还需将调节子下界提高到严格大于 $\sqrt D L(1,\chi_D)/6$，或给出另一种排除非平凡类群的算术方法。新稿尚待独立审查，未核定文献优先权。
