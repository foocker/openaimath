# 多项式高度可见的主分裂素数

研究稿 · 短区间渐近与去重检验，待独立复核。原题仍未解决。文献优先权尚未核定。

## 来源与版本

本次归档采用 `principal-primes-at-polynomial-height.tex`。文件名用于追溯工作稿，当前版本以同目录 main.tex 为准。 2026 年 12 月 16 日用 pdfLaTeX 编译为 13 页，核对了标题、作者、交叉引用和版面。模型字段记录可核实的原研究会话信息。本次整理使用 GPT-6。

## 有限检查及适用范围

取 $\alpha=7/8,b=1/3$，逐域对两种符号去重。1,857,957 个域共 682,049,359 个正解，得到 681,945,892 个域与素数的组合，去掉 103,467 次重复。最大区块的归一化观测为 0.951004，积分主项约为 0.951207。

[去重结果](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/extended-prime-norm-checks.json) · [积分主项区间](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/short-main-term-intervals.json) · [去重复核脚本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_extended_prime_norms.py) · [区间计算](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/certify_short_main.py)

这里的奇数条件加在判别式上。观察到的素数是主分裂素数的一部分，不能用该上界限制全部主分裂素数。

## 待独立审查

核对局部范数密度、双曲线截断、两种符号和多个生成元间的重复，以及从一般奇判别式到指定子族时例外量是否足够。
