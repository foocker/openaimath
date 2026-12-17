# Reiter 单项式范数方程中的独立常数

*Independent constants in Reiter's monomial norm equation*

Qian Feng · 7 页 · 2026 年 12 月 17 日整理

固定非零多项式 $D\in\mathbb Q[x]$，考虑

$$
A^2-DB^2=cx^e,\qquad A,B\in\mathbb Q[x],\quad c\in\mathbb Q^\times,\quad e\ge0.
$$

指数 $e$ 为整数。把所有解的 $|c|$ 在 $\mathbb Q^\times/\mathbb Q^{\times2}$ 中的平方类取线性张成，记为 $W_D$。Reiter 的问题询问可以得到多少个彼此独立的常数。

## 上界与例外

定理 1 证明，除 $D=dx^{2r}$ 外，$\dim_{\mathbb F_2}W_D\le2$，且无重根二次多项式可以达到该上界。在例外情形下，维数无穷，但所有非零有理特化都给出同一个域 $\mathbb Q(\sqrt d)$。

第 2 节用正规化曲线上的除子和导子处的同余刻画多项式解。第 3 至 4 节分别处理几何上为平方的情形及无重根二次多项式。第 5 节讨论特化并给出可指定两个独立正有理平方类的例子。

## 假设与结论范围

- 平方类取自 $|c|$，变量 $A,B$ 均允许为一般有理系数多项式。结论针对多项式恒等式。
- 例外情形允许任意多个独立常数，但非零特化所得的域固定。对变化的二次域不能藉此取得第三个独立常数。
- 常数平方类的限制本身没有给出特化域的类数分布。

## 单独编译

本目录的 `main.pdf` 由 `main.tex` 生成。复制这一个源文件即可编译。使用完整的 TeX Live 或具备相同宏包的 TeX 发行版，在文件所在目录运行以下命令。

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

也可直接运行 `pdflatex -no-shell-escape -halt-on-error main.tex` 三次，使编号和目录稳定。参考文献已写入正文源文件，无需 BibTeX、联网或其他研究稿。
