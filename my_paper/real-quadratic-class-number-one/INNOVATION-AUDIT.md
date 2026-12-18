# 十份稿件的创新性初筛

检查日期为 2026 年 12 月 18 日。本文覆盖目录中的九篇研究稿，以及补充札记《平方区间中的类数一实二次域有限证书》。目标是标出值得作为新结果主张的定理，并记录可见的先行工作和尚未解决的优先权风险。本文不是同行评审、正确性证明或发表保证。

## 先读结论

### 最强的新结果候选

**第09篇《Independent constants in Reiter's monomial norm equation》**。初步新颖性判断是：相对于 Reiter 1985 年的问题及本轮已核对的 Reiter 1988 年短文，主定理很可能是新结果，也是十篇中与明确先行猜测对应最直接的一篇。Reiter 1985 年在第763页提出，非恒定 $D$ 的单项式范数方程能否出现三个平方类独立常数，并猜测存在这样的例子。当前稿给出任意 $A,B\in\mathbb Q[x]$ 的秩至多二定理，单项式平方形 $D=d x^{2r}$ 为例外，并构造达到秩二的例子。Reiter 1988 年短文确实包含一个四次 $D$、二次 $B$ 的常数范数例子和符号消元方法，但没有陈述独立常数秩界或三独立常数结论。它与本稿的例子构造有关，不构成已知主定理的直接先行结果。更广文献检索和独立证明复核仍待完成，因此优先权仍属初步判断。

### 第 01 篇的主结论已被公开预印本覆盖

**第 01 篇改标 R。** 在实二次域五阶扭结第一矩这一特例上，本稿的对数上界优于 Peng–Wu。但 [Bhargava–Janbazi 的预印本](https://hexagonmath.org/2612.02827) 已在定理 1 和推论 22 中分别给出全族和固定同余子族的均值 $6/5$，蕴含本稿三个主定理的算术结论。作者确认第 01 篇较早版本也已发布在 Hexagon，且时间早于该预印本。12 月 12 日原稿和其哈希在本地归档中可复核；若要在后续版本中主张公开优先权，应引用较早 Hexagon 记录的永久链接和首发日期，并说明该公开版本具体包含哪些定理。下文列出逐条比较及其范围。

### 其他值得检验的新结果候选

第02篇的固定范数薄族调节子下界与有界素数簇上的小奇类数，单域对数平方判据已有先行工作；第04篇的算术级数中 $(h_D,6)=1$ 正比例下界；第06篇指定小素数分解条件族中的二次 $L$ 值高斯极限；第07篇两个固定素数主分裂同时使其余小素数惰性的构造；第08篇素判别式族短单位周期中的主理想 Poisson 极限；第05篇特定判别式族中以 Hecke 作用恢复普通类群的定理。这些陈述在本轮选取的精确标题和摘要检索中没有找到完全相同的先行结果，但各自都有邻近文献，尚不能写成“优先权已确认”。

### 应作为条件定理或补充结果呈现

- 第03篇的小理想方差主定理依赖文中列出的有效 Duke 型输入，应把条件放在摘要和主定理附近，并区分它与已有闭测地线/几何不变量等分布结果的对象差异。
- 第04篇的分裂素数有界直径和鲁棒性结论依赖 Pascadi–Thorner 大筛输入。五分之一门槛是从平均主分裂比例到类数一无穷性的归约，所需下界仍未证明。
- 第10份平方区间札记是 $n\le10^6$ 的有限计算定理。Stephens–Williams 等已有大范围实二次类数计算。它适合保留为带证书的计算补充，不宜包装成类数一无穷性或一般新算法。

## 标记含义

| 标记 | 含义 |
| --- | --- |
| **A：优先作为新定理候选** | 找到一个直接相关的明确问题或先行陈述，当前定理给出清楚的扩展。仍需正确性审查和更广文献核对。 |
| **B：有新颖性候选** | 有具体家族化定理，当前检索未找到同一结论，但已有近邻文献或证明输入尚未独立复核。 |
| **C：混合或条件稿** | 含可单独审查的候选结果，也含依赖假设的结论、文献组合或未完成归约。需拆分主张。 |
| **R：有直接重叠风险** | 已找到较早公开且主题直接相交的先行稿，需明确比较定理和输入。 |
| **F：有限计算结果** | 结果只适用于给定的有限范围，发表价值主要来自新数据和可复核证书。 |

## 逐篇标记

| # | 稿件 | 值得标识的核心结果 | 近邻先行工作与重叠判断 | 标记与修订建议 |
| ---: | --- | --- | --- | --- |
| 01 | [Bounds and a conditional mean for 5-torsion in real quadratic class groups](mean-real-quadratic-five-torsion/README.md) | 五阶扭结第一矩上界、固定局部条件下的均值 $6/5$ | Bhargava–Janbazi 定理 1 推出本稿定理 1.1、1.2 的算术结论，推论 22 覆盖定理 1.3 的所有局部族。 | **R**。主结论已覆盖。命题 2.2 和推论 14.1 的独立价值待核。 |
| 02 | [Regulators near a square and small odd class numbers from bounded prime clusters](fixed-norm-regulators/README.md) | 固定 $g$ 的二次多项式族中低范数元稀少及调节子下界；有界间隔素数簇中构造奇类数和更小类数 | Diao 的一般判别式族给出几乎处处较弱的调节子下界，但其例外集不能直接传到本稿的薄族。Reiter、Yamamoto 已有由小范数主理想推出大基本单位的判据。Bernardini 给出不同族的强类数界。Banks–Freiberg–Maynard 提供分块素数簇输入。本轮未找到固定范数族的同型统计或本稿的联合结论。 | **B**。固定范数薄族统计及带奇类数、有界素数间隔的小类数族均是新颖性候选。单域对数平方型调节子判据属于已知背景。须由专家复核固定范数计数、BFM 定量变体、素数局部符号和例外集传递。 |
| 03 | [Small ideals in real quadratic fields: Variance, products and the class group](logarithmic-small-ideals/README.md) | 每类小本原理想占用的二阶矩界，以及由此得到的乘积覆盖和类群推论 | Duke 的闭测地线等分布、Einsiedler–Lindenstrauss–Michel–Venkatesh 的相关工作，以及 Humphries–Nordentoft 2025 的实二次域几何不变量稀疏等分布是近邻。统计对象和本稿的小范数理想类分布不同，但使用的几何动力学输入相连。 | **C**。所有摘要和定理须醒目标明有效 Duke 型假设。把新方差核、条件性算术应用、有限群推论各自标记。若输入仅是项目内部接受的不等式，暂不能把算术结论称为无条件新结果。 |
| 04 | [Split primes in real quadratic fields: Generation, principal ideals and class number one](one-fifth-threshold/README.md) | 算术级数内至少 $65.01\%$ 的候选域类数与 $6$ 互素；在大筛假设下，小分裂素数生成、删除鲁棒性和有限判据 | Belabas–Fouvry、Fouvry 的二次类数整除性与低阶扭结筛，Bhargava–Taniguchi–Thorne 的三次域计数，Pascadi–Thorner 的大筛是直接背景。本稿有多个命题来源不同，尚未找到同一个公开来源同时给出 $65.01\%$ 常数和所述鲁棒生成结论。 | **C**。优先单列 $65.01\%$ 作为待审候选新定理。将大筛依赖下的直径结论标为条件性。五分之一门槛是推论路径，不能写成已证明类数一无穷性。逐项核对三次环主项、算术级数均匀性、诱导特征大筛适用范围和剩余误差。 |
| 05 | [Real quadratic class groups and class numbers from two Hecke actions](weight-one-hecke/README.md) | 特定判别式族中，以权一 Hecke 代数系数域恢复普通类群；以合数水平实 Jacobian 的模二惰性 Hecke 核恢复普通类数 | Deo–Medvedovsky 2024 研究的是水平 3 和 5 的模二大 Hecke 代数及平凡剩余表示处的局部结构；Darmon–Lauder–Rotger 研究实二次域的 overconvergent 权一广义特征形式与类域。Kedlaya–Medvedovsky 和 Taylor 的素水平二面体系统、重数结果是模二部分的近邻。所查资料与本稿的水平、空间和输出对象不同，未发现同一特殊族上的类群精确恢复定理。 | **B**。初步判断两项结果均有新颖性候选，已按两条路线分别补入近邻文献及差异说明，并润色摘要、引言和说明页。优先权仍待更广检索与专家核查，长证明及各输入定理的适用性也未独立复核。 |
| 06 | [Gaussian fluctuations of quadratic L-values with prescribed small primes](gaussian-fluctuations/README.md) | 在 $D=(2n+1)^2-4p$、指定 $p$ 分裂且其余 $q\le y$ 全惰性的稀疏族中，证明去掉已固定欧拉因子后的对数 $L$ 值以 $\sqrt{y\log y}$ 归一化趋于标准高斯，且对移动的 $p\le y$ 一致 | Granville–Soundararajan 研究全体基本判别式的总体分布。Dahl–Lamzouri、Dahl–Kala 分别研究 Chowla 族和固定连分数型多项式族的总体尾分布/随机模型。Lamzouri 预设小素数分裂并以高矩构造大 $L$ 值。它们均未给出本稿指定惰性模式下的条件高斯极限；Cochrane–Granville–Zheng 2026 是不完全字符和的技术输入。 | **B**。经针对性核对，主结论仍是新颖性候选。关键增量在稀疏指定局部条件、$p$ 的移动一致性及尾项高斯尺度。需由专家继续查引文与索引库，并独立核验局部族计数、移动 $p,y$ 的矩估计和全 $L$ 值尾部替换。 |
| 07 | [Two principal split primes and the least other noninert prime](principal-split-primes/README.md) | 固定两个素数同时主分裂，并让其余非惰性素数至少增长到 $c\log\log Z$，同时构造 $\gg(\log Z)^\alpha$ 个不同域 | Yamamoto 的大基本单位构造、Banks–Freiberg–Maynard 的素数簇技术及相关局部筛是背景。此次精确标题检索没有找到相同的主理想双素数与最小非惰性素数结论。 | **B**。这是最清楚的家族构造候选之一。发表前须确认“两个主理想”对两个共轭素理想的定义、去平方因子后的域互异性，以及 $p$ 固定而 $Z$ 任意大的量词顺序。 |
| 08 | [Small principal ideals in real quadratic fields of prime discriminant](small-principal-ideals/README.md) | 素判别式变化时，短单位周期片段内小主理想点过程的 Poisson 极限和高重数渐近 | Ghosh–Kirsebom–Roy 研究 Gauss 测度下连分数数字的极值与点过程；Baier–Mazumder 研究实二次域带素数限制的 Diophantine 逼近；Kala–Miska 研究素数平方根连分数偏商。对象接近但不完全相同。 | **B**。明确区分“单位周期内主理想点过程”与一般连分数极值理论。检查从连分数词到理想计数的映射、素数判别式平均和极值常数 $12/\pi^2$，避免把标准 Gauss 过程结论当成新增。 |
| 09 | [Independent constants in Reiter's monomial norm equation](monomial-norm-equation/README.md) | 非例外 $D$ 的平方类秩至多 $2$，单项式平方例外的秩无界但特化域固定；二次例子达到秩 $2$，并给出每个亏格的构造 | Reiter 1985，第756页定义问题，第763页猜测非恒定 $D$ 能否有三独立常数，并证明 $B_i=1$ 的特例有界。Reiter 1988 全文给出四次 $D$、二次 $B$ 的常数范数例子和 APL 符号消元，没有陈述独立常数秩界或三独立常数结论；其例子构造是近邻背景。 | **A，初步判断很可能是新结果，值得润色。** 当前主定理直接回应 1985 年问题；Reiter 1988 不直接覆盖所述秩界。投稿前应引用并区分该文的常数范数示例，独立复核正规化曲线的除子秩界、导子处同余刻画和例外族的无限独立构造。固定曲线的 Siegel 推广属于附加结果，需另查优先权。 |
| 10 | [Certified Class-Number-One Fields in Square Intervals up to One Million](square-interval-certificates/README.md) | 对全部 $2\le n\le10^6$ 的平方区间提供类数一域及可逐行复核证书 | Stephens–Williams 1988 已计算素判别式至 $10^9$ 并给出多个长区间计算；Srinivasan 1998 给出无条件实二次类数算法。当前有限覆盖扩展到此前未在本轮来源中找到的平方区间全覆盖范围，但结果仍是有限数据定理。 | **F**。保留为计算附录或数据论文候选。需在投稿前检查早期表格是否已隐含覆盖这些区间，并公开小区间生成元清单与大区间 CSV 的生成来源。不要宣称一般算法优先权或任何无穷性。 |

## 第02篇专项复核

**初步判断为 B 类新颖性候选，核心定理值得继续润色。** 当前检索没有发现完全相同的固定范数薄族调节子估计，也没有发现同时满足奇类数、有界素数间隔和本稿类数上界的判别式族。这个判断表示有明确的新结果候选，不代表优先权或证明正确性已经确认。

本稿第一条主线固定 $|g|\ge2$，考察 $D_t=t^2-4g$。主定理称，除 $O_{g,A,B}(T/(\log T)^A)$ 个参数外，范数至多 $(\log T)^B$、实高度足够小的代数整数只能来自 $\mathbb Q^\times\gamma_t^{\mathbb Z}$，由此得到几乎处处的调节子下界
\[
R(K_t)\gg (\log T)^{5/2}\frac{\sqrt{\log_3 T}}{\log_2 T}.
\]
Diao 的 2026 年预印本 Theorem 1.3 对一般非平方整数判别式控制小 Pell 解的例外数，并推出几乎处处 $\log\epsilon_D\gg (\log D)^{3/2}/\sqrt{\log_2D}$。本稿对象是只有约 $\sqrt X$ 个成员的多项式薄族，给出的例外数在该族尺度上有实质意义，且调节子指数更强。Diao 的全体判别式例外界无法直接推出本稿结论。Reiter 1985 Theorem 1.7 在若干小而独立的主理想范数已存在时给出有效调节子下界，属于直接的结构背景，但没有给出本稿所需的薄族频率和例外估计。两者分析工具相邻，本稿也明确把有限素数位置行列式与 Diao 的 Taylor 权重方法作了比较，因此新颖性应落在薄族定量和更强结论上，不能仅凭方法名称主张完全独立。

非平方范数部分进一步给出固定平方范数 $g=\nu^2$ 的例外估计，并在 $\nu$ 非平方、判别式基本且普通类数为奇数时推出更强调节子下界。这是第二个可独立检验的结果候选。由小范数主理想推出大基本单位的单域判据已有 Yamamoto, *Real quadratic number fields with large fundamental units*, Osaka J. Math. 8 (1971), 261–270，以及 Reiter, *Effective lower bounds on large fundamental units of real quadratic fields*, Osaka J. Math. 22 (1985), 755–765, Theorem 1.7。Bernardini 2026 Theorem 1.3 也给出多个互素主理想范数的推广。特别是本稿命题 14.1 的对数平方型格点下界，应按这些已知判据处理，不能列为主要新结果。本稿的潜在增量主要是固定多项式族中低范数元素的稀疏性、例外集强度及奇类数应用。润色版已补入 Yamamoto 与 Reiter 原始文献，并将固定范数 $g$ 与素数间距四分之一的记号分别写为 $g$ 与 $\nu$。有关证明的独立核验仍未完成。

第二条主线先用 Banks–Freiberg–Maynard 的分块 Maynard–Tao 筛产生有界长度区间，再为若干移位赋予素数 Legendre 符号向量。立方体距离引理挑出一对高度负相关的标签，使对应的二次字符 Euler 乘积同时偏小。由此得到两种族规模。取 $y\asymp\log N$ 时有 $X^{1/2-o(1)}$ 个判别式，类数界的第二对数因子接近 Bernardini 的完整倒数幂。取 $y=(\log_2 N)\log_3N$ 时，稿件声称每个大 $X$ 有至少 $\sqrt X/(\log X)^C$ 个互异基本判别式 $D=pq\in(X,2X]$，其中 $p,q\equiv3\pmod4$、素数间隔有界、普通类数为奇数，且
\[
h_D\ll_{s,\varepsilon}
\frac{\sqrt D\,\sqrt{\log_2D}}
 {(\log D)^{5/2}(\log_3D)^{1-\varepsilon}}.
\]
Bernardini Theorem 1.1 的判别式族不同，数量至少 $X^{1/2-\varepsilon}$，其上界为 $\sqrt D/((\log D)^2\log_2D)$。本稿后一个族的计数规模更大，并额外规定奇类数和有界素数间隔；其调节子带来的 $5/2$ 次对数也使类数界在渐近上更强。新意来自这些条件与界的联合构造。BFM 已有分块存在性论证，本稿不应把一般有界素数簇本身包装成新定理。其定量、对每个允许初始剩余类的推导属于本稿证明输入的加强版本，仍需逐项核实。命题 13 的对数平方型调节子估计及由奇类数将范数 $g^2$ 的主理想开平方为范数 $g$ 的主理想，均应作为 Yamamoto–Reiter 型既有机制说明，而非新贡献。

其余结论须分层呈现。主分裂素数比例结果明确依赖稿内列出的解析估计，并限于 $\lambda>8/5$，应标为条件结论。固定范数有限检验允许例外集，不能视为类数一无穷性结果。稿件也明确承认其类数仍随 $D$ 增长，未解决实二次域类数一无穷性。

本轮针对性阅读了稿件摘要、主定理、固定范数计数、分块筛、符号分配、Euler 乘积尾项及类数应用，并对照 Diao 2026、Bernardini 2026、Reiter 1985 和 Banks–Freiberg–Maynard 2014 的相关陈述。2026 年 12 月 18 日的润色版已修正文献题名与书目格式，明确每个素数簇的全部跨组乘积同时满足结论，并统一固定范数和间距参数的记号。现已按作者确认为 Qian Feng，准备 Hexagon 的 MSC 与标签信息留在说明文件中，没有插入论文首页。单文件编译通过，交叉引用和页面已检查。长证明仍未独立认证。建议重点复核非极大序的导子计数、固定范数恒范数情形的归约、平方筛、BFM 分布定理在 $Q=2W$ 及所有初始剩余类上的均匀应用、移除例外判别式后的簇数量，以及局部 Legendre 符号约束对 Euler 积常数的影响。

**结论维持 B。** 固定范数薄族调节子定理和有界素数簇中的小奇类数定理都值得单独作为主结果候选。BFM 的分块筛与 Yamamoto 型主理想范数调节子下界应作为已有输入清楚引用。现有核查足以支持继续润色和请专家复核，尚不足以写成优先权已确认或证明已认证。

## 第09篇专项复核

**初步判定为很可能包含新结果，值得润色成独立论文。** 1985 年论文第763页的原话背景是：在 $B_i=1$ 的情形，独立常数个数至多为二；若想构造三个，非恒定的 $B_i$ 是必要的，作者猜测存在较复杂的例子。当前稿的定理 1 覆盖一般多项式 $B_i$，证明除 $D=d x^{2r}$ 外秩至多二。例外族确有无穷多个常数平方类，但每个非零特化仍落在同一个二次域，因此要把“解决 Reiter 的猜测”限定在非退化、特化域变化的范围。这个限定和例外分类是文章的重要内容。当前判断是对已查文献的初步优先权判断，距离完整文献审查和独立证明确认仍有一步。

另有 Reiter 1988 年题名相近的文章 *Multivariable polynomial operations and the monomial norm equation*，发表于 *ACM SIGAPL APL Quote Quad* 19(2)，第2–4页，DOI [10.1145/379354.379361](https://doi.org/10.1145/379354.379361)。Crossref、OpenAlex 和 Semantic Scholar 的书目记录标出作者为 Clifford Reiter；本轮已读取作者下载的全文 `projects/real-quadratic-class-number-one/379354.379361.pdf`。文章主体介绍稀疏多项式表示和 APL 函数。数学例子部分设 $e=0$、$B$ 为二次单首项多项式、$D$ 为四次单首项多项式，通过对 $A^2-B^2D=c$ 求导导出系数约束，再用符号消元寻找一个常数范数解。文中第一种消元得到完全平方但称对数论问题无用；另一种得到参数化的常数范数示例，具体简化留作练习，并称该例子是后续构造的原型。全文没有给出独立常数平方类秩界，也没有三独立常数的结论。因此它是例子构造和计算方法的近邻文献，未发现对本稿主定理的直接覆盖；本稿的构造部分应引用并说明差异。

我针对性阅读了当前 `main.tex` 的主证明链。把 $D$ 拆成平方因子与无平方因子部分后，稿件将恒等式编码为导子子环的单位；正规化曲线上支撑于 $0,\infty$ 的除子群给出秩界，模导子同余再处理重复因子。几何平方情形另行分类，单项式平方例外用逐次选择新素因子构造独立常数。这个思路在本轮初步阅读中连贯，未发现会立即否定主定理的明显错误。目前结论仍是初步阅读意见，尚待独立证明认证。

正式润色前优先完成三项工作。第一，在稿件中引用 Reiter 1988，并说明它展示的是四次多项式的常数范数例子与符号消元方法。第二，请人独立复核函数域单位群到导子同余核的识别，以及两端点分歧时的秩界。第三，单独核查逐次选素数的例外构造和固定曲线上的 Siegel 推论，并通过 MathSciNet、zbMATH、学位论文库继续做更广优先权搜索。附加的固定曲线命题有潜在价值，现有文献核查不足以将它单列为已确认的新结果。

## 第 01 篇逐定理比较

**作者决定。** 第 01 篇已有版本保留在 Hexagon，不再润色或另发一个重复版本。后续文献说明可引用现有 Hexagon 记录；本决定只针对第 01 篇，不影响其他稿件审查。

比较对象为普通类群，按正基本判别式 $1<D\le X$ 排序。记 $S_5(X)$ 为各域中被 5 消去的元素数之和，计入单位元。下表比较[本稿](mean-real-quadratic-five-torsion/main.tex)与两份公开预印本的定理陈述，未独立审定三份证明。

| 本稿 | 与 Peng–Wu v3.1.0 比较 | 与 Bhargava–Janbazi v1 比较 |
| --- | --- | --- |
| 定理 1.1，$S_5(X)\ll X(\log X)^C$，稿内直接证明 | 对方定理 1.2 取 $m=5$ 给出两种符号合计 $O(X^{5/4})$，由非负性也适用于实域。本稿在这个特例有严格的渐近改进。对方还处理一般奇数阶。 | 对方定理 1 和式 (1) 给出 $S_5(X)=18X/(5\pi^2)+o(X)$，蕴含本稿的上界。 |
| 定理 1.2，在式 (8.2) 下有 $S_5(X)\ll X$ 和秩尾界 | 对方定理 1.1 在 Pagano 定理 C.30(i) 的情形 (U) 对正和 (C.34) 的估计下得 $O(X^{29/26})$。本稿引用 C.18(i)，上界更小，两套输入不同。 | 全族渐近式直接给出 $O(X)$。秩至少 $m$ 时每项至少为 $5^m$，故也有一致的 $O(5^{-m}X)$ 计数界。 |
| 定理 1.3，在第 1.2 节的附加输入下，对固定局部族求得均值 $6/5$ | 对方的上界不能确定均值。 | 对方推论 22 对任意固定模数、任意剩余类集合形成的正密度族给出相同均值，未另列本稿的输入假设。 |
| 推论 1.4，$5\nmid h_D$ 的相对下密度至少 $19/20$ | 单凭上述上界推不出该常数。 | 由推论 22 直接得到。被 5 消去的元素数减一后均值为 $1/5$，而 $5\mid h_D$ 时至少为 4。 |

**局部条件的范围。** 本稿在有限多个素数 $p$ 处指定非空紧开集 $\mathcal A_p\subseteq\mathcal F_p$。每个集合都有有限个剩余类邻域构成的覆盖，可统一细分为模 $p^{k_p}$ 的剩余类之并。中国剩余定理将这些条件合成模 $M=\prod_p p^{k_p}$ 的剩余类集合。其余素数只要求判别式基本，且本稿给出族密度 $\delta_{\mathcal A}>0$。因此推论 22 适用于每一个这样的族，包括在 2 和 5 处的限制。本稿也没有给出随 $X$ 增长的模数上的一致误差。

**研究时间线。** migration.json 记载第 01 篇原稿有 2026 年 12 月 12 日的来源，并记录 TeX 哈希 26a99885398ddea28a8a8cb369813c0c117b2e050954e962b6c584a2ebfc725c。该哈希与本地归档 _archive/flat-2026-12-12/Average_5_Torsion_in_Real_Quadratic_Class_Groups.tex 相符；归档文本已有对数上界定理。作者进一步确认该稿较早版本已发布在 Hexagon，且早于 Bhargava–Janbazi 的公开版本。当前工作区没有作者 Hexagon 记录的链接和版本日期，也没有逐字节比对该公开版本与 12 月 12 日归档稿；后续稿件应引用 Hexagon 永久链接，并列清楚首发版本已包含的定理。Bhargava–Janbazi 稿本署期 12 月 14 日，平台标注公开于 12 月 16 日。本稿有界平均和均值两份合并来源记为 12 月 16 日；公开旧版是否含这些后增结果，需以 Hexagon 版本记录确认。以上日期用于区分结果强弱、独立研究时间和公开优先权。

**证明路线的差别与交集。** 12 月 12 日稿中的对数上界从五阶类群元素出发，两次在实嵌入矩形中选短向量，导出带符号的整数范数关系，再用二次差分、除数矩、合根计数和成对三次同余直接估计整数元组。该论证没有使用 C.18、C.31 或定理 5.7，也不计数二元五次型轨道。它与 5-torsion-9.tex 的主渐近证明在目标和核心分析工具上确有区别，但两者仍共用 Pagano 的成对三次同余等代数结构。对数上界的结论弱于 6/5 均值所蕴含的 $O(X)$，其独立价值主要在证明路线及对数上界本身。

当前合并稿的定理 1.3 则与 5-torsion-9.tex 的几何主项证明共享更多结构。两稿都以两个格中的原始向量作标记，计算每个五阶类的五个标记并扣除单位理想上的一个标记，使用对应的成对三次同余格、局部测度和 Pagano 的 theta/等分布输入。5-torsion-9.tex 进一步以二元五次型的 Hessian 条件参数化这些标记，并证明只需两个素数的 joining 定理，由此给出无条件均值；本稿则把若干 Pagano 输入列为假设。不能把本稿的均值部分笼统称为与该文完全不同的新方法。该文另给出虚二次域均值 2、二元五次型轨道计数渐近式及内容为 5 的轨道比例 1/30，这些不属于本稿结论。

**仍值得核查的计数命题。** 本稿命题 2.2 在式 (8.2) 下对整数元组集 $\mathcal T(Q)$ 给出权重 $(gQ/\min(v,w))^{1/10000}$ 的总和 $O(Q^4)$。推论 14.1 控制所选表示中生成元为有理数或 $\min(v/g,w/g)\le X^{1/4}/B$ 的例外类，给出 $O(XB^{-1/10000})$，其中 $1\le B\le X^{1/4}$。这与定理 1.2 中的类群秩尾界是两个问题。

Bhargava–Janbazi 的命题 10 和 13 已有短向量和带符号区域的估计。其命题 13 要求判别式在每个整除 $g$ 的素数处基本。本稿的 $\mathcal T(Q)$ 允许额外元组。例如取 $Q=16$ 和 $(a,b,v,w,s,r,e)=(1,163,3,3,6,243,1)$。此时 $g=3$，$q=t=1$，单位同余可取 $l=\xi=1$，且 $bv^2-aw^2=1458=sr$。恢复的判别式为

$$
\frac{(bs-ar)^2-4a^2bw^2}{v^2w^2}=6597=9\cdot733.
$$

该元组满足本稿的条件，在 3 处却不基本。这只说明命题 13 的字面条件不能直接套用到整个 $\mathcal T(Q)$。仍需检查其第 7 节证明能否放宽条件，以及额外元组的控制有无独立应用。现阶段不把这一区别计作已确认的新结果。

## 第 05 篇专项复核

**初步判断为 B 类新颖性候选，值得继续润色。** 本稿包含两个彼此独立适用的结论，不能笼统作为一个 Hecke 代数分解结果陈述。

第一项在特定的素判别式或两素数乘积族中，证明水平 $3D$ 的权一 Hecke 代数里，非实且在 $2$ 处不分歧的系数域因子恰好组成普通类群群代数去掉平凡特征后的副代数。由此恢复普通类群同构类型及类数。相关背景包括 Deligne–Serre 的权一 Artin 对应、Rohrlich 对实二次域字符的计数、Darmon–Lauder–Rotger 关于实二次域类域与 overconvergent 权一广义特征形式的研究，以及单个新形式自扭的计算判据。已检索文献研究了这些邻近对象，但未发现对本文经典权一系数域因子给出相同恢复定理的工作。

第二项在 $D=rs\equiv5\pmod8$、$r,s\equiv3\pmod4$ 的两素数族中，以 $J_0(D)(\mathbb R)^0[2]$ 上有限的模二 Hecke 方程定义惰性核和全素数核，证明维数差满足 $n-a=2(h-1)+2eh$，从而恢复普通类数的奇部，并由 $h$ 为奇数得到 $h$ 本身。Deo–Medvedovsky 研究模二权空间所有权的素水平大 Hecke 代数，重点分析水平 $3$、$5$ 和平凡剩余表示处的局部结构；这与本文合数水平 Jacobian 实点上的特定核及类数输出有明显区别。Kedlaya–Medvedovsky、Taylor 关于素水平二面体系统与重数的结果是直接方法背景，但所查陈述没有给出本文两素数水平的维数公式。

本轮进一步查阅了上述论文的摘要、题名和书目信息，并把差异说明补入 `main.tex` 与 `README.md`。因此目前保留 **B**，没有升级为已确认优先权：尚未完成 MathSciNet、zbMATH、论文引用链、学位论文和作者全面检索，也未由专家逐项复核长证明、模二降水平与二进群概形等输入的适用性。摘要和引言已作有限润色，未扩大定理范围，也未将比较推论描述成两个 Hecke 模之间的同构。

## 第 06 篇专项复核

**初步判断为 B 类新颖性候选。** 主张应严格限定为如下条件极限定理。令 $y=(\log T)(\log_3T)/1000$，并在 $D=(2n+1)^2-4p$、$T\le n<2T$ 的平方自由值中，要求指定素数 $p\le y$ 分裂而所有其他素数 $q\le y$ 惰性。稿件证明该族有 $T^{1-o(1)}$ 个元素，并在族上均匀抽样时有

$$
\sqrt{y\log y}\log\!\left(L(1,\chi_D)/U_p(y)\right)\Longrightarrow\mathcal N(0,1),
$$

对每个固定整数阶矩成立，且对 $p\le y$ 一致。它不声称单独的类数 $h_D$ 服从高斯律；类数公式只给出 $h_DR_D$ 的对应表述。

**对照结果与差别。** Granville–Soundararajan 建立全体基本判别式上的 $L(1,\chi_d)$ 随机欧拉积总体分布。Dahl–Lamzouri 的主族是 Chowla 族 $D=4m^2+1$，给出整体分布和极大/极小尾估计；其高矩分析与本稿相关，但没有对一个稀疏局部条件子族给出标准化的剩余欧拉积中心极限定理。Lamzouri 2015 在 Chowla 族内预设一批小素数分裂，并用高矩控制剩余素数和来构造大 $L$ 值。这是本稿最接近的方法学近邻之一，但局部符号模式、目标（极大值与高斯涨落）及判别式族均不同。Dahl–Kala 将总体尾分布推广到固定的连分数型二次多项式族；该类多项式的判别式 $b^2-4ac$ 只能为 $(-1)^s$、$4(-1)^s$ 或 $16(-1)^s$，而本稿 $D_p(n)=4n^2+4n+1-4p$ 的多项式判别式是 $64p$，随素数参数变化，不在其固定系数假设内。即便总体随机模型可描述各个局部因子，也不能直接推出对密度为 $T^{-o(1)}$ 且由随 $T$ 增长的局部条件定义的事件具有足够误差精度的条件极限。Cochrane–Granville–Zheng 关于光滑模数不完全字符和的工作支撑本稿局部计数方法，本身没有相应的二次 $L$ 值极限定理。

因此本轮检索**未发现直接覆盖该条件高斯极限的公开结果**，保留 B 标记而不称为“优先权已确认”。当前初筛特别针对了上述主要近邻的论文正文与主定理，但未完成 MathSciNet、zbMATH、完整引文链、学位论文和领域专家审查，也未独立验证稿件的长证明。数学正确性仍是新颖性判断成立的前提。

## 文献核查记录

本轮实际核查了本地十篇稿件的摘要、主定理、作者列出的关键参考文献和状态文件，并查询了 arXiv、Crossref、OpenAlex、Zenodo 记录及若干出版商页面。最重要的直接对照如下。

1. Qian Peng and Peiwei Wu, *First moments of torsion in quadratic class groups*, [Zenodo v3.1.0](https://zenodo.org/records/24888755)，2026 年 12 月 7 日。核对了第 1 页定理 1.1 和 1.2。第 2 页说明其定理 11.1 的 $225/208+\varepsilon$ 属于特定模数的短向量方程计数，不能当作全族第一矩指数。
2. Reiter, *Effective lower bounds on large fundamental units of real quadratic fields*, Osaka J. Math. 22 (1985), 755–765. [DOI](https://doi.org/10.18910/7183)。该文 Theorem 1.7 给出由若干小而独立的主理想范数推出调节子下界的有效判据，直接关联第02篇的单域对数平方估计。第763页的问题陈述则是第09篇最直接的先行文献。
2a. C. Reiter, *Multivariable polynomial operations and the monomial norm equation*, ACM SIGAPL APL Quote Quad 19(2) (1988), 2–4. [DOI](https://doi.org/10.1145/379354.379361)。已阅读全文。文章介绍 APL 稀疏多项式操作，并以四次多项式的常数范数方程演示参数消元；未陈述平方类秩界或三独立常数定理。
3. Deo and Medvedovsky, *Mod-2 Hecke algebras of level 3 and 5*, Sel. Math. New Ser. 30 (2024). [arXiv:2208.00429](https://arxiv.org/abs/2208.00429) 与 [DOI](https://doi.org/10.1007/s00029-024-00961-3)。它研究小固定水平的模二 Hecke 代数，属于第05篇的必要对照。
3a. Henri Darmon, Alan Lauder, and Victor Rotger, *Overconvergent generalised eigenforms of weight one and class fields of real quadratic fields*, Adv. Math. 283 (2015), 130–142. [DOI](https://doi.org/10.1016/j.aim.2015.07.007)。是第05篇权一部分的主题近邻；研究 overconvergent 广义特征形式和类域。
3b. Kiran Kedlaya and Anna Medvedovsky, *Mod-2 dihedral Galois representations of prime conductor*, Open Book Series 2 (2019), 325–342. [arXiv:1806.04653](https://arxiv.org/abs/1806.04653)；Noah Taylor, *On Seven Conjectures of Kedlaya and Medvedovsky*, [arXiv:2001.01814](https://arxiv.org/abs/2001.01814)。对应第05篇模二部分的素水平系统计数与重数近邻。
4. Humphries and Nordentoft, *Sparse equidistribution of geometric invariants of real quadratic fields*, J. Eur. Math. Soc. 27 (2025). [DOI](https://doi.org/10.4171/jems/1691)。它研究实二次域窄类中的闭轨几何对象与子群稀疏等分布，是第03篇近邻。
5. Ghosh, Kirsebom and Roy, *Continued fractions, the Chen–Stein method and extreme value theory*, [arXiv:1904.07582](https://arxiv.org/abs/1904.07582)。它研究 Gauss 测度下连分数数字的极值与点过程，是第08篇近邻。
6. Stephens and Williams, *Computation of real quadratic fields with class number one*, Math. Comp. 51 (1988), 809–824. [DOI](https://doi.org/10.1090/S0025-5718-1988-0958644-7)。另有 Srinivasan, *Computations of class numbers of real quadratic fields*, Math. Comp. 67 (1998), [DOI](https://doi.org/10.1090/S0025-5718-98-00965-X)。二者影响第10份有限计算的优先权描述。
7. Bernardini, *Upper bounds on class numbers of real quadratic fields*, Monatsh. Math. 210 (2026), 371–392. [DOI](https://doi.org/10.1007/s00605-026-02202-5)。其判别式族中的小类数定量与第02篇有近邻关系。
8a. Y. Yamamoto, *Real quadratic fields with large fundamental units*, Osaka Math. J. 8 (1971), 261–270。Reiter 1985 引述其单域主理想范数判据，第02篇命题 13 的对数平方下界有直接前例。
8b. Y. Diao, *On the average of class numbers of indefinite binary quadratic forms*, [arXiv:2610.28001v1](https://arxiv.org/abs/2610.28001v1), posted 2026-10-20。Theorem 1.3 对一般非平方判别式给出小 Pell 解的例外集界，第02篇已作定量比较。
8c. W. D. Banks, T. Freiberg and J. Maynard, *On limit points of the sequence of normalized prime gaps*, [arXiv:1404.5094v2](https://arxiv.org/abs/1404.5094v2)。核对了 Theorem 4.2、Theorem 4.3 及 Lemmas 4.4–4.6，第02篇的分块素数筛和剩余类均匀性以其为主要输入。
8. A. Granville and K. Soundararajan, *The distribution of values of $L(1,\chi_d)$*, GAFA 13 (2003), 992–1028, [arXiv:math/0206031](https://arxiv.org/abs/math/0206031)；A. Dahl and Y. Lamzouri, *The distribution of class numbers in a special family of real quadratic fields*, Trans. AMS 370 (2018), 6331–6356, [arXiv:1603.00889](https://arxiv.org/abs/1603.00889)。它们是第06篇总体分布与随机欧拉积的基础对照。
8d. A. Dahl and V. Kala, *Distribution of class numbers in continued fraction families of real quadratic fields*, Proc. Edinburgh Math. Soc. 61 (2018), 1193–1212, [DOI](https://doi.org/10.1017/S0013091518000159), [arXiv:1611.02424](https://arxiv.org/abs/1611.02424)。其定理 2、5 给出固定连分数型多项式族的总体尾分布及复矩近似。
8e. Y. Lamzouri, *Extreme values of class numbers of real quadratic fields*, Int. Math. Res. Not. 2015, [DOI](https://doi.org/10.1093/imrn/rnv054), [arXiv:1501.01003](https://arxiv.org/abs/1501.01003)。其 Chowla 族构造预设小素数分裂并控制剩余素数和以产生大 $L$ 值，是第06篇的方法近邻。
8f. T. Cochrane, A. Granville and J. Zheng, *Mixed incomplete character sums of rational functions with smooth moduli*, [arXiv:2601.10927v1](https://arxiv.org/abs/2601.10927)。本稿采用其不完全字符和估计作为光滑模数计数的技术输入；该文没有二次 $L$ 值分布结论。

9. Manjul Bhargava and Fatemehzahra Janbazi, *Binary quintic forms and the mean number of 5-torsion elements in class groups of quadratic fields*, [Hexagon 2612.02827 v1](https://hexagonmath.org/2612.02827)，平台标注 2026 年 12 月 16 日，文稿署期 12 月 14 日。核对了[原文第 1 页定理 1](https://hexagonmath.org/pdf/2612.02827#page=1)、[第 30 页推论 22](https://hexagonmath.org/pdf/2612.02827#page=30)及第 14、17 页命题 10、13。这里记录的是预印本公开情况，未据此认定期刊发表或独立发现的先后。
11. 当前工作区副本 [5-torsion-9.tex](../../projects/real-quadratic-class-number-one/5-torsion-9.tex) 与上述预印本的署名、标题和 2026 年 12 月 14 日署期相符。其主要方法和结果范围按全文阅读作了上述比较。
10. Carlo Pagano, *The average 5-torsion in class groups of imaginary quadratic fields*, [2026 年 12 月 3 日手稿](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/average_5_torsion.pdf)。本稿所引 Git blob 为 73189298f79dad2de9e547704e85373dba83b281。定义 C.15 的格与本稿第 8 节相同。定理 C.18(i) 中第一极小值大于 1 时省去的倒数项至多为 1，可由常数项吸收，故其陈述足以给出式 (8.2)。

还需在全面投稿前补查 MathSciNet 与 zbMATH 的关键词、引文和作者检索，并由领域专家检查没有被摘要检索遗漏的论文、学位论文或预印本。本轮没有完成对每篇长证明的独立验证，也没有确认所有定理的文献优先权。

## 投稿前建议的标识动作

1. **在稿件首页或内部状态中标记**。第09篇为“直接回应 Reiter 问题的高优先级新定理候选”。第01篇注明 Bhargava–Janbazi 和 Peng–Wu 的定理范围。第02篇注明单域对数平方调节子判据已有 Yamamoto–Reiter 先行工作，并将薄族定量和素数簇联合结论标为优先权待专家核查。第05、06篇按本轮专项复核保留 **B 类新颖性候选**，并注明优先权待更广检索及专家审查。第04、07、08篇写“本轮检索未发现同一结论，优先权待专家核查”。第03篇及第04篇大筛部分标成条件性。第10份标成有限计算札记。
2. **第 01 篇依作者决定不再润色或另发 Hexagon。** 保留现有记录和版本历史，不创建重复版本。
3. **只把可审定的结论放进摘要**。第03篇、第04篇、五阶扭结稿均须把依赖条件写在摘要和主定理处。第04篇末尾的无穷性缺口不可省略。
4. **作者与致谢需人工确认**。目录中的论文分别沿用不同署名和 AI 协作记录。提交前由实际作者核实署名、贡献声明、AI 援助披露和引用版本，不能从整理记录自动推定作者身份或优先权。

## 最终判断

当前判断是第09篇主定理相对于 Reiter 1985 和已读的 Reiter 1988 很可能是新结果，值得继续润色。Reiter 1988 提供四次多项式的常数范数例子和 APL 消元方法，没有陈述平方类秩界或三独立常数定理，未发现它直接覆盖本稿主结论。第09篇主证明初步阅读连贯，独立证明审查、更广文献搜索和固定曲线附加命题的优先权核查仍待完成。第01篇主定理已被公开预印本覆盖；本地归档显示其中的对数上界可能早于该预印本公开形成，但公开优先权和带权计数的独立价值仍待核。第05篇两项主结果与第06篇的指定小素数条件下高斯极限，经本轮针对性比较后均保留为 **B 类新颖性候选**；第05篇已按要求润色，第06篇本轮只更新了初筛记录，尚未确认两者的优先权。第02篇的固定范数薄族定量及小奇类数素数簇结论仍是值得深入核查的新结果候选，但其单域对数平方调节子机制已有 Yamamoto–Reiter 先行工作。第04、07、08篇也存在值得继续查证的新结论，不过本轮证据不足以给出“优先权已确认”的标记。第03篇的主要算术陈述是条件结果。第10份是有限计算贡献。以上是文献初筛判断，不代表其中任何证明已达到发表要求。






## 2026-12-18 第06篇润色与投稿定位补记

第06篇已完成英文摘要、引言和定理表述整理，清理了重复说明及不必要的素数定理引文，并重编译为 10 页 PDF。编译检查无未解析交叉引用或版面溢出警告。创新性仍标为 **B 类候选**，因为文献优先权审查与长证明的独立数学复核尚未完成。若通过这些核验，稿件题材适合数论专业期刊评审；目前证据不足以断言它已达到核心期刊投稿标准。类数公式推论仅给出 $h_D R_D$ 的极限分布，不应表述为类数 $h_D$ 本身的极限分布。
## 2026-12-18 第07、08篇专项复核与第05篇横向比较

### 第07篇

定向核对的主近邻是 Yamamoto, *Real quadratic number fields with large fundamental units* (Osaka J. Math. 8 (1971), Theorem 3.2)，其构造保证任意两个预先指定有理素数在无穷多个实二次域中主分裂；Bernardini, *Upper bounds on class numbers of real quadratic fields* (Monatsh. Math. 210 (2026), Theorem 2) 研究一组近平方判别式及类数上界；Banks–Freiberg–Maynard 的平滑模数分布和素数间隙方法是本文筛法输入。它们没有给出本文同时规定“除两个固定主分裂素数以外，所有不超过 $c\log\log Z$ 的素数惰性”并在无界 $Z$ 子序列上计数至少 $(\log Z)^\alpha$ 个不同基本判别式的同型结论。arXiv 与 OpenAlex 的定向标题、关键词检索未发现直接覆盖。判断维持 **B 类新颖性候选**，不构成完整优先权确认。核心核验点是 BFM 平滑模数定理的量词和异常模数处理、线性筛余项、有限候选素数中原根的计数，以及去平方因子后域的互异性证明。

### 第08篇

Ghosh–Kirsebom–Roy, *Continued fractions, the Chen–Stein method and extreme value theory* (arXiv:1904.07582) 研究 Gauss 测度下随机实数连分数数字的极值及极值点过程。Kala–Miska, *On continued fraction partial quotients of square roots of primes* (arXiv:2212.07198) 对素数平方根连分数中的特定偏商和周期结构作算术研究。Baier–Mazumder, *Diophantine approximation with prime restriction in real quadratic number fields* (Math. Z. 299 (2021), 699–750) 也是相关背景。Humphries–Nordentoft, *Sparse equidistribution of geometric invariants of real quadratic fields* (JEMS, 2025, arXiv:2211.05890) 的稀疏等分布对象是与窄类相关的双曲轨形，和本文短单位周期中的本原主理想点过程不同。定向 arXiv、OpenAlex 检索未发现与本文素判别式平均的理想泊松律、临界稀有事件公式和增长重数定理相同的结果，故维持 **B 类新颖性候选**。

本文关键的新技术主张是素数 $p$ 上 $\{(\sqrt p-1)/2\}$ 的定量区间差异估计，以及它向短连分数柱集和理想统计的传递。该 Vaughan 分解、二型和估计及对增长重数时的统一误差须由解析数论专家重点复核。另有文献完善问题：`README.md` 提到 Baier–Mazumder，但 `main.tex` 的 Context 和参考文献没有引用该文；正式投稿前应在正文相关工作处加入并解释对象差异。

### 与第05篇比较

按**结果直接性与潜在算术影响**排序，暂评为 **05 > 08 > 07**。第05篇在具体判别式族中恢复整个普通类群或普通类数，算术输出最直接；第08篇同时给出局部 Poisson 极限、稀有事件渐近及增长重数，统计结果更丰富；第07篇给出较精确而特别的构造，但数量只有 $ (\log Z)^\alpha $ 且尺度沿子序列，整体外延较窄。

按**证明可审查性**排序，当前稿件下第07篇相对聚焦；第08篇的素数差异估计与多个渐近区域转换需要专门复核；第05篇涉及权一 Artin 表示、模二 Hecke 模和 dyadic 群概形等多个深输入，整体核验负担最大。这不是正确性排序。三篇长证明均未完成独立认证，因此不能据页数、编译或文笔将任何一篇称为已达到投稿标准。第05篇当前结构和文献说明较成熟；第08篇需补相关工作引文，第07篇的贡献量词和限制需在摘要、引言保持醒目。

本轮检查还重编译了 05、07、08 三篇。最终 PDF 分别为 22、8、6 页，日志无未解析引用和版面溢出警告。该编译结果只确认 TeX 文档状态，不验证数学正确性。检索未覆盖 MathSciNet、zbMATH 的系统引文检索，也未征求领域专家意见。

## 2026-12-18 Hexagon 发布状态

作者确认以下五篇稿件已经上传至 Hexagon：

- 第 05 篇：`weight-one-hecke`
- 第 02 篇：`fixed-norm-regulators`
- 第 08 篇：`small-principal-ideals`
- 第 09 篇：`monomial-norm-equation`
- 第 06 篇：`gaussian-fluctuations`

已提供的 Hexagon 地址如下：

- [2612.03795v1](https://hexagonmath.org/2612.03795v1)
- [2612.03883v1](https://hexagonmath.org/2612.03883v1)
- [2612.03888v1](https://hexagonmath.org/2612.03888v1)

当前记录没有将三个地址擅自对应到五篇稿件中的具体篇目。其余两篇稿件仍在审核中。该状态依据作者提供的信息记录，未将 Hexagon 审核状态表述为期刊接收或优先权确认。
