# 实二次域类数一问题的独立论文

2026 年 12 月 17 日整理。原 21 份稿件归为 **9 篇英文论文，共 208 页**。每篇的中文说明、证明状态、PDF 和 TeX 均可单独使用。

**创新性初筛**见[十份稿件的创新性初筛](INNOVATION-AUDIT.md)。目前第 09 篇与先行问题的对应最清楚。第 01 篇作者决定保留现有 Hexagon 版本，不再润色或另发重复版本。其主均值结论已有更强先行结果。初筛未独立审定证明。

**实二次域类数一的无穷性仍未解决。** 若要查看最直接的充分条件，可从第 04 篇的命题 25.1 和第 32 节读起。若关注五阶扭结均值，可从第 01 篇的定理 1.1 至 1.3 和第 1.2 节读起。

## 论文目录

| 编号 | 论文与中文说明 | 页数 | 主要内容或条件 | 文件 |
| --- | --- | ---: | --- | --- |
| 01 | [实二次域五阶扭结的平均上界与条件均值](mean-real-quadratic-five-torsion/README.md) | 33 | 三个层次的估计与条件均值 6/5 | [PDF](mean-real-quadratic-five-torsion/main.pdf) · [TeX](mean-real-quadratic-five-torsion/main.tex) · [状态](mean-real-quadratic-five-torsion/STATUS.md) |
| 02 | [近平方调节子与有界素数簇中的小奇类数](fixed-norm-regulators/README.md) | 27 | 固定范数估计、奇类数上界和薄族上的检验 | [PDF](fixed-norm-regulators/main.pdf) · [TeX](fixed-norm-regulators/main.tex) · [状态](fixed-norm-regulators/STATUS.md) |
| 03 | [实二次域的小理想、方差、乘积覆盖与类群结构](logarithmic-small-ideals/README.md) | 33 | 无权方差的算术应用需要有效 Duke 估计 | [PDF](logarithmic-small-ideals/main.pdf) · [TeX](logarithmic-small-ideals/main.tex) · [状态](logarithmic-small-ideals/STATUS.md) |
| 04 | [实二次域的分裂素数、类群生成与类数一判据](one-fifth-threshold/README.md) | 62 | 类数一的平均下界仍待证明 | [PDF](one-fifth-threshold/main.pdf) · [TeX](one-fifth-threshold/main.tex) · [状态](one-fifth-threshold/STATUS.md) |
| 05 | [两种 Hecke 作用下的实二次域类群与类数恢复](weight-one-hecke/README.md) | 22 | 分别恢复普通类群和普通类数 | [PDF](weight-one-hecke/main.pdf) · [TeX](weight-one-hecke/main.tex) · [状态](weight-one-hecke/STATUS.md) |
| 06 | [指定小素数条件下二次 L 值的高斯波动](gaussian-fluctuations/README.md) | 10 | 给出指定小素数族中的高斯极限 | [PDF](gaussian-fluctuations/main.pdf) · [TeX](gaussian-fluctuations/main.tex) · [状态](gaussian-fluctuations/STATUS.md) |
| 07 | [两个主分裂素数与最小其他非惰性素数](principal-split-primes/README.md) | 8 | 构造两个主分裂素数，排除其余小素数 | [PDF](principal-split-primes/main.pdf) · [TeX](principal-split-primes/main.tex) · [状态](principal-split-primes/STATUS.md) |
| 08 | [素数判别式实二次域中的小主理想](small-principal-ideals/README.md) | 6 | 单位周期一段内的泊松极限和最大重数 | [PDF](small-principal-ideals/main.pdf) · [TeX](small-principal-ideals/main.tex) · [状态](small-principal-ideals/STATUS.md) |
| 09 | [Reiter 单项式范数方程中的独立常数](monomial-norm-equation/README.md) | 7 | 常数平方类的维数上界及例外 | [PDF](monomial-norm-equation/main.pdf) · [TeX](monomial-norm-equation/main.tex) · [状态](monomial-norm-equation/STATUS.md) |

## 补充计算札记

以下材料是独立的有限计算定理，不计入上表九篇研究稿，也不涉及类数一无穷性。

| 题目 | 结论 | 文件 |
| --- | --- | --- |
| [平方区间中的类数一实二次域有限证书](square-interval-certificates/README.md) | 对每个 $2\le n\le10^6$，证实开区间 $(n^2,(n+1)^2)$ 至少含一个类数一正基本判别式；附逐行证书与独立复核程序 | [PDF](square-interval-certificates/main.pdf) · [TeX](square-interval-certificates/main.tex) · [状态](square-interval-certificates/STATUS.md) · [复核数据](square-interval-certificates/replication/) |

每篇正文都给出自己的研究对象、主要结论、论证与参考文献。需要的本项目中间结果已在该篇展开，外部文献保留出处。论文采用原稿的数学论证，尚未经过独立审稿。条件性结论、有限计算和待证的下界分别标明。

## 原稿去向

前五篇共收纳 17 份原稿。共同定义和引理只陈述一次，后续证明使用篇内编号。后四篇分别研究特定族上的分布、两个素数的构造、单位周期内的局部统计及多项式范数恒等式，保留为单独论文。下表给出主要落点，部分共同引理在各篇引言或预备章节中统一陈述。

| 原稿标题 | 原目录 | 本版 | 主要位置 |
| --- | --- | --- | --- |
| 实二次域五阶扭结平均上界 | `average-five-torsion` | [01](mean-real-quadratic-five-torsion/main.pdf) | 第 1–7 节 |
| 实二次域五阶扭结的有界平均 | `bounded-average-five-torsion` | [01](mean-real-quadratic-five-torsion/main.pdf) | 第 1、2、8–14 节 |
| 实二次域五阶扭结的候选均值 6/5 | `mean-real-quadratic-five-torsion` | [01](mean-real-quadratic-five-torsion/main.pdf) | 第 1、2、15–22 节 |
| 近平方判别式的调节子与小范数 | `fixed-norm-regulators` | [02](fixed-norm-regulators/main.pdf) | 第 1–9 节 |
| 有界素数簇中的小奇类数 | `odd-prime-clusters` | [02](fixed-norm-regulators/main.pdf) | 第 10–17 节及附录 A–C |
| 小理想的无权方差、类群覆盖与子群指数 | `logarithmic-small-ideals` | [03](logarithmic-small-ideals/main.pdf) | 第 1–3、5–8、11、20 节及附录 A |
| 本原格点占用时间的精确方差 | `primitive-lattice-exact-variance` | [03](logarithmic-small-ideals/main.pdf) | 第 4 节 |
| 小基本单位实二次域中的稀疏理想类碰撞 | `small-unit-ideal-collisions` | [03](logarithmic-small-ideals/main.pdf) | 第 9 节 |
| 小理想乘积覆盖的锐阈值与混合 | `small-ideal-products` | [03](logarithmic-small-ideals/main.pdf) | 第 12–16 节 |
| 小理想类、算术张量与局部—整体障碍 | `class-structure-atg` | [03](logarithmic-small-ideals/main.pdf) | 第 10、17–19 节 |
| 算术级数中与六互素的实二次域类数 | `coprime-to-six` | [04](one-fifth-threshold/main.pdf) | 第 2–4 节 |
| 小分裂素数与实二次类群的有向直径 | `split-prime-diameter` | [04](one-fifth-threshold/main.pdf) | 第 5–12 节 |
| 多项式高度可见的主分裂素数 | `principal-primes-polynomial-height` | [04](one-fifth-threshold/main.pdf) | 第 13–18 节 |
| 实二次域短对数区间中的素理想分布 | `prime-ideal-intervals` | [04](one-fifth-threshold/main.pdf) | 第 19–24 节 |
| 主分裂素数的五分之一门槛与固定素数 3 的判据 | `one-fifth-threshold` | [04](one-fifth-threshold/main.pdf) | 第 1、25–32 节 |
| 权一 Hecke 代数中的实二次域类群 | `weight-one-hecke` | [05](weight-one-hecke/main.pdf) | 第 1–3 节 |
| 双素数水平模二 Hecke 核与实二次域类数 | `mod-two-hecke` | [05](weight-one-hecke/main.pdf) | 第 1、4 节 |
| 指定小素数条件下二次 L 值的高斯波动 | `gaussian-fluctuations` | [06](gaussian-fluctuations/main.pdf) | 全文 |
| 两个主分裂素数与最小其他非惰性素数 | `principal-split-primes` | [07](principal-split-primes/main.pdf) | 全文 |
| 素数判别式实二次域中的小主理想 | `small-principal-ideals` | [08](small-principal-ideals/main.pdf) | 全文 |
| Reiter 单项式范数方程中的独立常数 | `monomial-norm-equation` | [09](monomial-norm-equation/main.pdf) | 全文 |

## 编译与核查

取任一目录的 `main.tex` 放到空目录。使用完整 TeX Live 运行 `latexmk -pdf -halt-on-error main.tex`，也可连续运行三次 `pdflatex -no-shell-escape -halt-on-error main.tex`。无需本地章节文件、图片、外部数据库或其他论文。文献中的外部结果仍须按文中列出的版本和假设理解。

本版 PDF 均由对应单文件重新生成。已检查独立编译、交叉引用、文献标号、PDF 跳转与页面布局。未重新审定全部证明、数值实验或文献优先权。早期归档中有 5 份 PDF 曾与当时留存的 TeX 版本不完全对应，本次采用的是各目录中的 TeX。

## 版本追溯

`migration.json` 登记 21 份原稿的标题、作者、原研究批次、文件校验值和合并位置。模型及费用保留原始批次口径。文中署名沿用原稿，涉及两种署名时在正文中说明分工。

整理前的完整文件保存在项目论文根目录下的 `_archive/real-quadratic-class-number-one-20261217.zip`，其中保留原目录结构、原始 PDF 和 TeX、说明、状态、登记文件及相关索引。该备份不参与论文编译。
