# 主分裂素数的五分之一门槛与固定素数 3 的判据

归约与有限检验 · 平均下界仍待证明。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `one-fifth-threshold.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 19 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

取 $A=3$，对 1,857,957 个域比较普通类数枚举，1,423,999 个命中。另对 304 个固定间隔 120 的域独立测试，241 个命中。两组均无误判。截断值和解数的计算不读取类数。 原始混合族中有 1,505,240 个域的类数与 30 互素。

[短欧拉积核验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/euler-three-checks.json) · [精确区间核验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/three-window-census.json) · [去重窗口](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/one-fifth-checks-large.json) · [独立复算代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_euler_three.py) · [五阶扭结筛](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/screened-five-checks.json)

取 $A=3$，若能在无界多个尺度上使至少一次命中的域数减去至少三次命中的域数达到 $\gg X^{1/3+\delta}$，其中 $\delta>0$ 固定，就可推出无穷性。这个下界尚未得到。有限样本中没有误判，也不能保证任一新判别式都判对。

## 待独立审查

分开复核精确窗口、欧拉积近似的例外集，以及依赖角度分布和三阶扭结筛选的平均恒等式。对去重窗口需在同一域中按有理素数去重。
