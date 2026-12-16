# 本原格点占用时间的精确方差

独立研究札记 · Haar 概率下的方差公式。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `primitive-lattice-exact-variance.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 5 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

用 100,000 个样本对照四个截断值下的均值和方差。随机模拟及浮点误差只作为诊断。

[模拟与级数对比](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/primitive-lattice-variance-checks.json) · [计算代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_primitive_lattice_variance.py)

这里的平均取遍随机格。若要用于[算术小理想的二阶矩](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/logarithmic-small-ideals/)，还需将结果转移到一族闭测地线上，并控制观察长度和光滑化代价。

## 待独立审查

核查有向与无向本原向量的二倍因子、积分核在端点的控制、级数交换次序与锐截断的逼近。
