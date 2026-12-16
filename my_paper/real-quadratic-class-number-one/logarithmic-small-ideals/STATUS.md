# 小理想的无权方差、类群覆盖与子群指数

合并研究稿 · 以文中所列的有效 Duke 估计为输入。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `logarithmic-class-coverage.tex`、`unweighted-small-ideal-variance.tex`、`small-prime-subgroup-index.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 16 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

无权方差和子群扫描各覆盖至 $D\le10^6$ 的 303,957 个域。另对 $D\le4096$ 的 1,247 个域做群律和有序对检查。

[二阶矩检查](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/unweighted-ideal-variance-checks.json) · [子群扫描](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/small-prime-subgroup-scan-1000000.json) · [覆盖样例](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/logarithmic-coverage-checks.json) · [无权统计代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_unweighted_ideal_variance.py)

类群能由小理想生成或覆盖时，仍可能有许多非平凡理想类。未给出普遍可用的数值常数 C。

## 待独立审查

核查有效 Duke 估计的 Sobolev 范数、完整测地线族与普通类的重数、去掉双截断的误差、指标比较及张量展平的秩。
