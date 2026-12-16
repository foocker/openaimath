# 小理想乘积覆盖的锐阈值与混合

合并研究稿 · 有限群定理与算术应用分列。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `small-ideal-products-and-mixing.tex`、`rough-quotient-sixfold-coverage.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 6 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

两种精确算法对比 2,544 组参数，结果一致，另查 2,491 个循环群见证。对 $100\le D\le100000$ 的 30,364 个域，10,053 个类数一，34 个非平凡适用类群全部通过六重覆盖检验。

[一般阈值](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/product-threshold-checks.json) · [阈值代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_product_thresholds.py) · [算术检验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/rough-quotient-class-group-checks.json) · [卷积检查](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/small-ideal-product-checks.json)

锐性例子来自有限群。转到类群要用[无权方差估计](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/logarithmic-small-ideals/)及相应的类数素因子条件。不能据此断言存在无穷多满足这些条件的域。

## 待独立审查

核查 Kneser 稳定子取商后支撑的奇偶性、最小剩余类算法、严格阈值与循环群等号例子。对算术推论另查归一化和截止常数。
