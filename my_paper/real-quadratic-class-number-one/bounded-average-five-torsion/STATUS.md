# 实二次域五阶扭结的有界平均

加强稿 · 依赖 Pagano 的格点估计，待独立复核。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `bounded-average-five-torsion.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 11 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

重新运行精确算术检查，与存档一致。包含 216,708 次局部提升，30,000 组格向量和 30,000 组迹关系。对 $1<D\le100000$ 的 30,394 个域，五阶扭结总量为 34,690，其中 1,074 个域的类数被 5 整除。

[局部算术与类群统计](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/bounded-five-torsion-checks.json) · [复核脚本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_bounded_five_torsion.py)

隐常数没有小到足以推出正比例的类数与 5 互素。只控制五阶扭结，也无法排除其他素因子。

## 待独立审查

核对外部定理中的欧氏最小值、原始参数范围和格点变换。再检查两条带符号关系的重数、重叠素数一次整除时的提升、实子水平集以及最后的绝对收敛。
