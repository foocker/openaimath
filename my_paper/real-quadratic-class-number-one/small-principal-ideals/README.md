# 素数判别式实二次域中的小主理想

*Small principal ideals in real quadratic fields of prime discriminant*

Qian Feng · 2026 年 12 月 15 日 · 六页英文研究草稿

本次 Codex 实验使用的模型标签为 `gpt-6.3-astra`。操作者报告本次实验共花费 15 元，包含论文和相关研究笔记。

一个实二次域的单位周期里，可以找到多少个范数很小的本原主理想？本文在周期内固定一段，随素数判别式变化，研究这段里的理想数。证明使用素数指数和与连分数计数，无需假设 GRH 或 Vojta 猜想。

## 计数区间

从 $X<p\le 2X$、$p\equiv1\pmod4$ 的素数中等概率抽取 $p$，记 $H=\log X$。在 $K_p=\mathbb Q(\sqrt p)$ 中，只计非零本原主整理想 $\mathfrak a=(\beta)$。本原表示没有整数 $d>1$ 使得 $(d)$ 整除 $\mathfrak a$。取对数坐标
$$
t=\frac12\log|\beta/\bar\beta|\pmod{R_p},\qquad 0\le t<R_p,
$$
其中 $R_p$ 是调节子。固定 $0<b<1/20$，记 $M_p(T)$ 为同时满足以下两个条件的理想数。
$$
0<\frac{t}{\log p}-\frac14\le b,\qquad N\mathfrak a\le\frac{\sqrt p}{T}.
$$

## 三个尺度

**定理 1** 给出局部泊松极限。例如固定 $\lambda>0$ 时，$M_p(H/\lambda)$ 的极限分布是均值 $12b\lambda/\pi^2$ 的泊松分布。若在归一化的位置和范数组成的平面中取若干固定、不相交的矩形，极限计数相互独立。

**定理 2** 给出稀少事件的渐近式。固定正整数 $k$，令 $T/H\to\infty$ 和 $Y=X^b/T^{k-1/2}$。若 $Y\to\infty$，则
$$
\Pr(M_p(T)\ge k)\sim
\frac{1}{k!}\left(\frac{12\log Y}{\pi^2 T}\right)^k.
$$
若 $Y$ 趋于正的有限常数，文中公式 (1) 给出 $T^k\Pr(M_p(T)\ge k)$ 的极限。常数中出现欧拉函数，因为分母为 $d$ 的有限连分数段恰有 $2\varphi(d)$ 种，分母为一时计入空段。

**定理 3** 允许 $k$ 增长。若 $T\to\infty$ 且 $\log T=o(H)$，样本中最大的 $M_p(T)$ 渐近于 $bH/\log T$。例如取 $T=\exp(\sqrt H)$，对每个固定 $0<\alpha<b$，有 $X^{1-\alpha+o(1)}$ 个样本素数满足 $M_p(T)\ge\lceil\alpha\sqrt H\rceil$。

## 与原题的关系

局部计数还不能确定整个单位周期的长度。对这些素数判别式，普通类数为奇数。由类数公式，类数一等价于 $R_p>\sqrt p\,L(1,\chi_p)/6$。本文没有证明该不等式在无穷多个域中成立。内部验证的范围见证明状态说明，尚未完成独立审稿和文献优先权核查。
