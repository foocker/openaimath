# 中间结果按强度排序与合并说明

**最强的候选结论是固定局部条件下五阶扭结均值为 $6/5$。** 它对实二次域给出了具体的平均常数。若只接受较少的外部输入，同一方向还有独立的 $O(X)$ 总量上界。若按距离高斯问题的远近排序，优先看第 3、15 组的筛选和去重计数。

[下一步与关键不等式](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/notes/2026-12-16-next-steps/) · [计算复现](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/notes/2026-12-16-principal-prime-distribution/) · [论文目录与工作稿对应表](https://github.com/foocker/openaimath/tree/main/my_paper/real-quadratic-class-number-one)

## 排序口径

截至 2026 年 12 月 16 日，16 份工作稿归为 12 篇，历史 9 篇保留，共 21 篇。以下按结论成立时的数学分量、覆盖范围、相对改进与独立用途排成 18 组。相同问题的加强版本合列，另有假设较强的笔记单列。排序不代表审稿结果，所有新稿均待独立审查，未确认文献优先权。

三组合并涉及固定范数与非平方范数，小理想覆盖、无权方差与生成子群指数，以及乘积混合与锐六因子覆盖。随机格点与小单位算术族的平均对象不同，分开保留。主分裂的短区间、多项式高度与判别归约也分别成稿。下文 $D$ 为正基本判别式，$h_D$ 为普通类数，$R_D$ 为调节子，$\log_j$ 表示迭代对数。

## 优先审查的五组

### 1　[实二次域五阶扭结的均值](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/mean-real-quadratic-five-torsion/)

记 $t_D=|\operatorname{Cl}(\mathbb Q(\sqrt D))[5]|$。对满足固定有限组非空局部开闭条件的正基本判别式，稿件给出

$$
\frac{1}{|\mathcal A(X)|}\sum_{D\in\mathcal A(X)}t_D\longrightarrow\frac65.
$$

若成立，$5\nmid h_D$ 的相对下密度至少为 $19/20$。不加局部限制时，再用 Davenport–Heilbronn 的三阶扭结平均值，可得 $(h_D,15)=1$ 的下密度至少为 $47/60$。没有假设两项独立。该结果对固定条件有效，不能直接移到第 3 组的薄族。

- [12 月 12 日版本](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/average-five-torsion/)将项目总量上界降到 $O(X(\log X)^C)$。
- [有界平均版本](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/bounded-average-five-torsion/)引用 Pagano C.18(i)，去掉对数因子，并给出表示参数的尾界。单凭隐常数未知的 $O(X)$ 不足以推出 $19/20$。
- 具体均值稿另用 Pagano 的定理 5.7、C.31 和局部测度计算。优先复核实单位的五个标记、非极大整环筛与两次 Poisson 变换。[核查说明](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/notes/2026-12-16-mean-real-quadratic-five-torsion/)

### 2　[有界素数簇](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/odd-prime-clusters/)与[固定范数稿的非平方分支](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/fixed-norm-regulators/)

对每个充分大的 $X$，稿件在 $(X,2X]$ 给出至少 $\sqrt X/(\log X)^C$ 个不同的 $D=pq$。两个素数均为 $3\bmod4$，间隔有界，同时满足
$$
h_D\ \text{为奇数},\qquad
R_D\gg_\varepsilon\frac{(\log D)^{5/2}}{\sqrt{\log_2 D}},\qquad
h_D\ll_\varepsilon
\frac{\sqrt D\,\sqrt{\log_2 D}}{(\log D)^{5/2}(\log_3 D)^{1-\varepsilon}} .
$$
两篇分别提供合适的素数对和足够小的调节子例外集。可同时选出两组固定大小的素数，控制其全部交叉乘积。这个家族足够薄，普通的全体判别式几乎处处估计不能直接用。奇类数、类数大小和样本量的同步控制是排在第二的原因。类数上界仍趋于无穷。[组合推导和检验](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/notes/2026-12-16-near-square-regulators/)

### 3　[算术级数中类数与六互素的比例](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/coprime-to-six/)

在指定的素数与半素数混合族内，至少 $65.01\%$ 满足 $(h_D,6)=1$。族中要求 3 分裂、5 惰性。该比例在允许范围内的每个既约剩余类中成立。模数为一时，还可逐个指定 $7$ 至 $c_0\log X$ 的素数分裂或惰性。它直接排除了 2 和 3 两个障碍，是项目中通往 $1/5$ 路线最有用的筛选结果。该比例只适用于相应族，不能直接移到第二名的稀疏素数对上。

### 4　[固定范数二次整环中的小元素和单位](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/fixed-norm-regulators/)

固定 $|a|\ge2$，$K_t=\mathbb Q(\sqrt{t^2-4a})$，$T<t\le2T$，$(t,a)=1$。除去 $O_{a,A}(T/(\log T)^A)$ 个参数，稿件给出极大整环的
$$
R(K_t)\gg_{a,A}\frac{(\log T)^{5/2}\sqrt{\log_3 T}}{\log_2 T}.
$$
它还刻画小范数、低对数高度的全部非零代数整数，并给出所有固定正实数阶的类数矩上界。允许偶类数和非基本的 $t^2-4a$。相较第二名，适用面更宽，调节子下界中的迭代对数因子略弱。

### 5　[短对数区间中的素理想分布](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/prime-ideal-intervals/)

在 $Y=X^\alpha$、$\alpha>10/7$ 时，对典型奇类数域，稿件同时控制每个理想类与任意位置的单位长度对数区间。特别有 $P_D/S_D=(1+O(X^{-\eta}))/h_D$，其中 $S_D$ 为区间 $(Y,2Y]$ 内分裂素数数目，$P_D$ 数其中主分裂者。即使 $h_D$ 增长，相对误差依然有意义。独立方法价值集中在正向与逆向系数的大筛项 $N+X^3$，略去小幂损失。优先核查共同分歧处的局部因子、跨域对偶和零密度估计。


## 有独立用途的结构与分布结果

### 6　[小理想覆盖、无权二阶矩与生成子群指数](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/logarithmic-small-ideals/)

以有效 Duke 等分布和理想类对应为基础。所有充分大的 $D$ 上，每个类可写成两个范数各自不超过 $C\sqrt D/\log D$ 的本原理想类之积。无权方差进一步给出定量控制，支撑多篇后续推论。

### 7　[权一 Hecke 代数恢复普通类群](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/weight-one-hecke/)

在两类指定判别式上，系数域及重数决定整个普通类群的同构类型。恢复的信息比单独确定类数更多。

### 8　[素数判别式小主理想](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/small-principal-ideals/)与[早期统计稿](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/principal-ideal-poisson.tex)

在限定的对数位置窗口得到强度 $12/\pi^2$ 的局部泊松极限、稀少事件过渡公式及最大重数。窗口只占单位周期的一段。

### 9　[多项式高度的主分裂素数](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/principal-primes-polynomial-height/)

$1/2<\alpha<1$、$0<b<\alpha-1/2$ 时，典型域中有 $z\le X^b$ 表示的不同素数占分裂素数的比例渐近于 $4b\log X/(\sqrt D L(1,\chi_D))$。另有任意固定多项式高度的数量级上界，说明这部分比例趋于零。

### 10　[两固定素数主分裂](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/principal-split-primes/)与[欧拉积加强稿](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/two-prime-euler-products.tex)

构造两个固定的主分裂素数，同时使其余一段小素数惰性。加强稿给出 $R_D\gg(\log D)^3$，也给出类数上界。更强的类数上界使用二次 Dirichlet GRH。族很薄，且可与增长的 2 秩并存。

### 11　[指定小素数后的二次 L 值高斯波动](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/gaussian-fluctuations/)

在带指定局部条件的近平方族上给出标准正态极限与各固定阶矩收敛。能控制类数公式中的 L 值，仍需另控调节子。

### 12　[模二 Hecke 核](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/mod-two-hecke/)

在特定两素数判别式上，从两套有限 Hecke 方程的核维数恢复普通类数，并控制半单性和重数。

### 13　[单项式范数方程](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/monomial-norm-equation/)

对变域构造给出至多两个独立常数平方类的界，并提供达到上界的例子。对 Reiter 所问构造有直接意义，不能排除其他类数一路线。

### 14　[任意定向的类群有界直径](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/split-prime-diameter/)与[小分裂素数分布](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/small-principal-split-primes.md)

使用 Pascadi–Thorner 大筛输入。对几乎所有符合条件的域，若类数最小素因子至少为 $\ell$，保留任意固定比例 $r_0>1/\ell$ 的分裂素数并任选方向，仍能用有界长度、互异有理素数的乘积覆盖每个类。相关版本见[对数幂](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/polylog-prime-class-diameter.md)、[幂次尺度](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/power-small-prime-class-diameter.md)及[短字长](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/short-prime-word-length.md)。


## 判据、方差与后续工具

### 15　[主分裂素数的五分之一门槛](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)

在 $(h_D,6)=1$ 的族上，用单位方程的带符号和恢复 $1/h_D$ 和类数一指示函数，支撑半径可逼近 $h_DR_D/5$。另有固定素数 3 的整数判据。以截断至 $(\log(2X))^3$ 的欧拉积选择搜索范围，误判数至多为 $X^{1/3+o(1)}$。新补的指数 5 子群筛给出从第 1 组走向与 30 互素所需的平均误差条件。归约未给出命中下界。

### 16　[本原格点的精确方差](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/primitive-lattice-exact-variance/)与[小单位理想碰撞](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/small-unit-ideal-collisions/)

前者给出随机格点方差核、首个修正项和方差严格小于均值的结果。后者在小基本单位的算术族上得到稀疏碰撞与二阶矩渐近。这两种平均的对象不同。

### 17　[小理想乘积、混合与锐覆盖](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/small-ideal-products/)

给出一般因子数的有限剩余类计算和一阶渐近。六因子情形，类数素因子均至少为 $5,7,19$ 时，锐方差阈值分别为 $4,14/3,24/5$。锐性只对抽象有限群成立，算术应用还需要第 6 组输入。

### 18　[类群结构及算术张量](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/class-structure-atg/)、[有限阿贝尔码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/finite-abelian-code-arithmetic-loss.tex)及[迁移稿](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/dec14-companion-transfer.tex)

包括低秩判据、局部与整体主性反例、有限码张量的算术损失分析。部分早期覆盖结论已有第 6 组的加强。缺少能对无限多个域强制低秩的输入。

**条件结果单列。** [二次域理想幂的局部重数](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/quadratic-ideal-powers.tex) 假设联合截断型 Vojta 不等式，导出对固定 $m$ 的逐域 $\#\mathrm{Cl}(K)[m]\ll_{m,\varepsilon}D^\varepsilon$ 等结果。结论有分量，关键假设须另审。固定扭结阶的控制仍允许类数含很大的素因子。

## 如何读这份排序

第 1 组最适合先请人独立审查。第 3、15 组适合继续攻原题。第 2、4 组给出了可用的稀疏族和异常集控制。第 5、9 组解释了为什么计数时必须区分主分裂素数、生成元和高度范围。第 14 组的 $1/5$ 是保留的生成元比例，第 15 组的 $1/5$ 是所需的主分裂比例，两种下界不能互换。

[下一步研究路线与检验指标](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/notes/2026-12-16-next-steps/)
