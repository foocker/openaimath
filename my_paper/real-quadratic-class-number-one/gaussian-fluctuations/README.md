# 指定小素数条件下二次 L 值的高斯波动

*Gaussian fluctuations of quadratic L-values with prescribed small primes*

Qian Feng · 10 页 · 2026 年 12 月 17 日整理

取 $T\le n<2T$，固定素数 $p\le y=(\log T)(\log_3 T)/1000$。在无平方因子的 $D=(2n+1)^2-4p$ 中，要求 $p$ 分裂，其余不超过 $y$ 的素数全部惰性。记这一族为 $\mathcal A_p$，把已固定的欧拉因子相乘得到 $U_p(y)$。

## 极限分布

定理 1.1 说明 $|\mathcal A_p|=T^{1-o(1)}$。在该族中等概率选取 $D$，有

$$
\sqrt{y\log y}\log\!\left(\frac{L(1,\chi_D)}{U_p(y)}\right)
\ \Longrightarrow\ \mathcal N(0,1).
$$

结论对允许的 $p$ 一致，且每个固定非负整数阶矩都收敛到相应的高斯矩。第 2 节在局部条件下计数，第 3 节控制欧拉乘积的尾部。末尾的推论用类数公式把分布改写成 $2h_DR_D/\sqrt D$ 的形式。

## 假设与结论范围

- $\log_3$ 表示三次迭代自然对数。判别式形状、无平方因子和素数分裂条件共同决定抽样族。
- 对任意大小为 $T^{1-o(1)}$ 的子族，文中所得的结论是未放大比值依概率趋于 1。放大后的高斯极限针对整个指定族。
- 类数公式控制类数与调节子的乘积。单独研究类数仍需要同一族上的调节子信息。

## 单独编译

本目录的 `main.pdf` 由 `main.tex` 生成。复制这一个源文件即可编译。使用完整的 TeX Live 或具备相同宏包的 TeX 发行版，在文件所在目录运行以下命令。

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

也可直接运行 `pdflatex -no-shell-escape -halt-on-error main.tex` 三次，使编号和目录稳定。参考文献已写入正文源文件，无需 BibTeX、联网或其他研究稿。
