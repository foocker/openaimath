# 2026 年 12 月 16 日的小理想与方差研究

## 工作前提与当前目标

依照用户要求，现有项目成果作为后续研究的工作基础。本次使用其中的有效 Duke 估计与普通理想类字典继续推导，没有重新开展这些输入的文献审查。原题所要求的类数一无穷性尚未证明。以下为已形成完整推导并配有计算检验的中间结果，其文献优先权尚未核定。

## 小素理想生成子群的指数

设正基本判别式为 \(D\)，\(H_D(y)\) 为范数至多 \(y\) 的素理想生成的普通理想类子群。对项目分析输入允许的固定小常数 \(\theta>0\)，在
\[
D^{1/2-\theta}\le y\le c_0\sqrt D
\]
内得到
\[
[\operatorname{Cl}(K_D):H_D(y)]
\le 1+\frac{A\sqrt D}{y\log D}.
\]
证明使用精确的子群方差恒等式，同时给出剩余生成元数量界。研究稿为 `artifacts/small-prime-subgroup-index.tex`，对应 PDF 已生成。

## 相等权重的小理想二阶矩

令 \(N_g(y)\) 为普通理想类 \(g\) 中范数至多 \(y\) 的本原整理想数，\(P_D(y)=\sum_gN_g(y)\)，并设 \(p_D(g)=N_g(y)/P_D(y)\)。同一范围内有
\[
h_D\sum_gp_D(g)^2-1\le\frac{A\sqrt D}{y\log D}.
\]
这里每一个小本原理想均使用相同权重。证明通过本原格向量对展开、时间平均和去截断，将已有加权结论推进到无权计数。

令 \(B_D(y)\) 为两小本原理想有序乘积为主理想的个数。共轭给出
\[
B_D(y)=\sum_gN_g(y)^2.
\]
对于素判别式 \(D\equiv1\pmod4\)，取固定 \(C>2A\)，并令 \(y=C\sqrt D/\log D\)，最终有
\[
h_D=1\quad\Longleftrightarrow\quad 2B_D(y)>P_D(y)^2.
\]
这是有效的等价判据。目前尚未证明右侧不等式对无穷多个判别式成立。研究稿为 `artifacts/unweighted-small-ideal-variance.tex`。

### 阈值常数的修正

原研究稿曾把上述固定半数判据的条件误写为 \(C>A/2\)。使用证明中的 \((1+A/C)/3<1/2\) 时发现，该条件实际要求 \(C>2A\)。现已在研究稿中修正并重新生成 PDF。在较低的原尺度 \(C>A/2\)，下文给出的可变阈值判据仍然成立。

## 小理想的三因子覆盖与乘积分布

设 \(V=h_D\sum_g p_D(g)^2-1\)。当 \(h_D\) 为奇数且 \(V<2\) 时，每个理想类都是三个小理想类的乘积。因子各自的范数至多为 \(y\)，乘积范数允许达到 \(y^3\)。这不是单个代表理想范数界的改进。

若 \(V\le v<2\)，则任意 \(k\ge2\) 个独立等概率小理想的乘积满足
\[
\left|h_D\Pr([\mathfrak a_1\cdots\mathfrak a_k]=g)-1\right|
\le v(v/2)^{(k-2)/2}.
\]
该界同时适用于每个商群。有限群结论中的方差阈值 \(2\) 是最佳的，指数三子群上的均匀概率达到这一障碍。对 \(y=C\sqrt D/\log D\)，素判别式允许任意固定 \(C>A/2\)。在此尺度，选择 \(A/C<v<2\) 后，正确的类数一判据为
\[
h_D=1\quad\Longleftrightarrow\quad 3B_D(y)>(1+v)P_D(y)^2.
\]

若类数所有素因子至少为奇素数 \(\ell\)，则 \(V<\ell-1\) 同样给出与类数无关的谱隙。另有明确的因子数结论。对整数 \(k\ge3\)，只要
\[
V<\min\{\ell-1,2k/3\},
\]
每个类就是 \(k\) 个小理想类的乘积。因而项目已有的类数与六互素族，在任意固定 \(C>A/4\) 下具有六因子覆盖。一般有限群的生成支撑上，阈值 \(2k/3\) 可以取到。

证明使用 Fourier 反演、字符共轭成对和 Kneser 加法定理。研究稿为 `artifacts/small-ideal-products-and-mixing.tex`。独立整数检验已覆盖 12,434 个奇类数域、49,717 个小理想分布及 472,345 条卷积不等式。另检验 8,190 个循环群对称子集及 3,600 个随机对称整数权重分布，共 348,000 条卷积不等式。完整数据见 `artifacts/small-ideal-product-checks.json`。这些有限检验不确定分析输入中的渐近常数。

## Haar 随机格点占用时间的精确方差

此项结果独立于 Duke 估计与算术输入。对 unimodular 格空间上的对角流，取本原向量测试函数
\[
f_W(\Lambda)=\frac12\sum_{v\in\Lambda_{\rm prim}}
W(|v_1v_2|)\rho\!\left(\frac12\log|v_1/v_2|\right),
\qquad Z_{W,T}=\int_0^T f_W(a_t\Lambda)\,dt.
\]
这里 \(\rho\) 是固定、非负、紧支撑且积分为一的函数。对 \(0<c<1/2\) 以及支撑在 \((0,c]\) 的允许截断 \(W\)，证明
\[
\operatorname{Var}Z_{W,T}=T\mathcal V(W)+O_\rho(c),
\]
其中
\[
\mathcal V(W)=\frac2{\zeta(2)}\int W^2+
\frac8{\zeta(2)^2}\iint W(q)W(q')\mathcal K(qq')\,dq\,dq',
\]
\[
\mathcal K(s)=\frac12\log s+\gamma-\frac{\zeta'(2)}{\zeta(2)}+
\zeta(2)\sum_{k\ge1}\binom{4k}{2k}
\frac{\zeta(4k+1)}{\zeta(4k+2)}s^{2k}.
\]
该级数在 \(0<s<1/4\) 绝对收敛。对锐截断 \(W=\mathbf1_{(0,c]}\)，有
\[
\mathcal V(c)=\frac{2c}{\zeta(2)}-
\frac{8c^2}{\zeta(2)^2}\log(1/c)+
\frac{8\bigl(\gamma-\zeta'(2)/\zeta(2)-1\bigr)c^2}{\zeta(2)^2}
+O(c^6),
\qquad 0\le\mathcal V(c)<\frac{2c}{\zeta(2)}.
\]
完整研究稿为 `artifacts/primitive-lattice-exact-variance.tex`。

## 小单位给出的稀疏碰撞定理

该项为直接算术结果，无需 Duke 估计。设 \(R_D\) 为调节子，并令 \(Y=2ye^{R_D/2}/\sqrt D\)。对 \(1\le y\le\sqrt D/4\)，有
\[
0\le B_D(y)-P_D(y)\ll_\varepsilon D^\varepsilon
\left(\frac{y^2}{\sqrt D}\log(2+Y)+Y\right).
\]
若 \(Y<1\)，则精确地没有非对角碰撞。证明将主乘积的生成元约化到单位基本区间，计数
\[
1\le|z|\le Y,\qquad |x^2-Dz^2|\le4y^2
\]
的整数解，再控制对应的理想因子对数。

结合 Burgess 估计得到的本原理想数渐近式，若 \(R_D\le(1-\delta)\log D\)，则在固定幂范围
\[
D^{1/4+\sigma}\le y\le D^{1/2-\theta},\qquad
\sigma+\theta<1/4
\]
内，存在 \(\eta>0\) 使
\[
B_D(y)=P_D(y)(1+O(D^{-\eta})),\qquad
|\{g:N_g(y)>0\}|=P_D(y)(1+O(D^{-\eta})).
\]
特别地，沿平方自由的 \(D=4n^2+1\) 取值，有
\[
\left(h_D\sum_gp_D(g)^2-1\right)\frac{y\log D}{\sqrt D}
\longrightarrow\zeta(2).
\]
该结果确定了方差界数量级的一个极限常数。该族的类数增长，因此此项本身没有构造类数一族。研究稿为 `artifacts/small-unit-ideal-collisions.tex`。

## 运行完毕的计算

- 小素理想生成子群扫描覆盖 \(D\le10^6\) 的全部 303,957 个正基本判别式，含 83,463 个类数一域。结果位于 `artifacts/small-prime-subgroup-scan-1000000.json`。
- 无权二阶矩自测在 1,247 个域、12,679 个理想和 180,261 个有序对上通过独立模根枚举及理想类乘法检验。全扫描同样覆盖 303,957 个判别式。素判别式中，\(C=2,4\) 的上述主乘积判据未出现假阳性，\(C=1/2,1\) 仍存在有限扫描范围内的假阳性。数据位于 `artifacts/unweighted-ideal-variance-checks.json`。这项有限检验不证明渐近常数。
- Haar 随机格点模拟在十万个独立样本、\(T=1000\) 及 \(c=0.01,0.025,0.05,0.1\) 上与精确方差公式吻合。另做百万样本、\(T=1\) 的步长交叉检验。结果位于 `artifacts/primitive-lattice-variance-checks.json`。
- 已完成 \(D=40000000001\) 的低调节子样本。其类数为 12,730，调节子约为 12.89922。取 \(y=1515\) 时有 \(P_D(y)=1530\)，且 \(B_D(y)/P_D(y)-1\approx0.020915\)。标准化方差约为 1.38586，与趋向 \(\zeta(2)\) 的结论一致。

## 正在推进的步骤

下一阶段研究大调节子的算术机制，尤其是小主理想乘法关系能否给出更强的调节子下界，以及如何在无穷多个奇类数判别式上强制 \(2B_D(y)>P_D(y)^2\)。原问题的这一全局步骤仍然缺失。
