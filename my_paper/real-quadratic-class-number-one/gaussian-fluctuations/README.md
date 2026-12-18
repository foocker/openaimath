# 指定小素数分解条件下二次 L 值的高斯波动

*Gaussian fluctuations of quadratic L-values under prescribed splitting conditions*

Qian Feng · 10 页 · 2026 年 12 月 18 日整理

## 主要结果

令
\[
y=\frac{(\log T)(\log_3 T)}{1000},\qquad D=(2n+1)^2-4p,
\]
其中 $T\le n<2T$，$p\le y$ 为素数。取 $D$ 为正的基本判别式，并要求 $p$ 分裂、其他不超过 $y$ 的素数全部惰性。记所得族为 $\mathcal A_p$，并令 $U_p(y)$ 为这些已固定的局部欧拉因子之积。

稿件证明 $|\mathcal A_p|=T^{1-o(1)}$，且在 $\mathcal A_p$ 上均匀抽取 $D$ 时，

$$
\sqrt{y\log y}\log\!\left(\frac{L(1,\chi_D)}{U_p(y)}\right)
\ \Longrightarrow\ \mathcal N(0,1),
$$

其中收敛对所有 $p\le y$ 一致，所有固定阶矩也一致收敛。另证明在任意满足 $\log |E_T|/\log T\to1$ 的子族上，未归一化比值 $L(1,\chi_D)/U_p(y)$ 依概率趋于 $1$。

## 结论边界与投稿判断

本结果是指定稀疏局部条件族上的二次 $L$ 值极限定理候选。定向文献核对尚未发现同一条件高斯极限，但完整优先权检索和长证明独立审查仍未完成。类数公式只给出 $h_D R_D$ 的分布，不能单独推出类数 $h_D$ 的高斯分布。

经独立核验后，可考虑数论专业期刊。现阶段不足以判断已达到核心期刊投稿标准，更不能保证录用。投稿前应重点复核局部计数命题、平方因子剔除、短欧拉积替换及相应例外集估计。

## 单独编译

本目录的 `main.pdf` 由 `main.tex` 生成。使用 TeX Live，在文件所在目录运行：

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

参考文献已写入源文件，无需 BibTeX。