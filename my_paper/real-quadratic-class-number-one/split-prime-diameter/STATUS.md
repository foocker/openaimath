# 小分裂素数与实二次类群的有向直径

研究稿 · 依赖诱导特征大筛，待复核。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `all-discriminant-bounded-diameter.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 10 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

对 30,394 个域的属特征与分裂情况做有限核对，其中 17,960 个域的普通类数为偶数。另查小群上定向删选的边界情况。

[属特征及有限群检验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/diameter-and-genus-checks.json) · [复核脚本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_diameter_and_genus.py) · [幂次尺度笔记](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/power-small-prime-class-diameter.md)

保留比例是可用生成元占分裂素数的比例。[主分裂均值问题](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)要求估计落在主类中的比例。两者在 $\ell=5$ 时都出现 $1/5$，含义不同。

## 待独立审查

先复核 Pascadi–Thorner 大筛对本族的适用性及导子重数，再查属特征分离、潜在例外实特征和相邻步长平均。
