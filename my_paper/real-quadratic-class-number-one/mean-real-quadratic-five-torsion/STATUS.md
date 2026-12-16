# 实二次域五阶扭结的候选均值 6/5

加强稿 · 含外部计数输入，待独立审查。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `mean-real-quadratic-five-torsion.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 17 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

复算了 20,000 组生成元、20,000 组相位和 99 个局部基本值的检查。另对 $1<D\le10^6$ 的 303,957 个域逐一统计，五阶扭结总量为 354,245，五秩至少为 2 的有 3 个。有限均值约 1.1654，不能代替极限证明。

[代数与相位核验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/mean-five-torsion-checks.json) · [局部检查代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_mean_five_torsion.py) · [分族统计](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/coprime-fifteen-checks.json) · [类群计数代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_coprime_fifteen.py)

本稿使用[有界平均稿](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/bounded-average-five-torsion/)的加权尾界，另需 Pagano 稿件的五次相位抵消、均方和局部测度估计。它没有随模数增长的一致误差，无法据此断言在素数判别式或奇类数族也有相同比例。把这一步变成可检验假设的筛法见[五分之一门槛稿第 1.1 节](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)。

## 待独立审查

逐项核对实嵌入标记、消失的主类标记、非极大整环筛、两次 Poisson 变换和 Pagano 定理 5.7 与 C.31 的适用范围。对外部文献的核查止于所引用的命题和归一化。
