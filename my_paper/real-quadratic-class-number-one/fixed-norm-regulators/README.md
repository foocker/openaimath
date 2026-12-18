# 近平方调节子与有界素数簇中的小奇类数

*Regulators near a square and small odd class numbers from bounded prime clusters*

Qian Feng · 27 页 · 2026 年 12 月 18 日整理

## Hexagon 提交信息

- **MSC 2020**　Primary 11R27; Secondary 11R29, 11N36
- **Tags**　Real quadratic fields; Regulators; Class numbers; Quadratic orders; Prime clusters; Sieve methods; Quadratic characters
- **Author**　Qian Feng

稿件摘要已列出核心结论、条件性结果及类数一无穷性尚未解决的范围。

固定整数 $|g|\ge2$，取 $T<t\le2T$ 且 $(t,g)=1$。多项式 $x^2-tx+g$ 的根给出范数为 $g$ 的元素。正文先区分二次序与极大序，再把实嵌入高度限制转化为调节子下界。单域中由小范数主理想推出对数平方型调节子下界已有 Yamamoto、Reiter 等先行判据。本文着重研究固定范数薄族中的例外频率和更强调节子下界。

## 固定范数如何用于素数簇

对间距被 8 整除的奇素数 $p,q$，令 $t=(p+q)/2$、$\nu=|p-q|/4$，则 $pq=t^2-4\nu^2$。限制素数间距后，只需处理有限多个固定范数。让 $\nu$ 为非平方数，并利用普通类数为奇数的条件，就能应用推论 2.6。

推论 10.3 给出更具体的结论。固定 $s\ge1$ 与 $0<\varepsilon<1$，充分大的 $X$ 对应至少 $\sqrt X/(\log X)^C$ 个互不相交的有界长度区间。每个区间内有两组各 $s$ 个素数，任取一对跨组素数，其乘积 $D=pq\in(X,2X]$ 都是基本判别式，普通类数为奇数，且

$$
h_D\ll_{s,\varepsilon}\frac{\sqrt D\sqrt{\log_2 D}}
 {(\log D)^{5/2}(\log_3 D)^{1-\varepsilon}}.
$$

这里 $\log_j$ 表示迭代 $j$ 次的自然对数。第 16 至 17 节进一步讨论同一族上的主分裂素数和固定范数 3 的有限检验。

## 假设与结论范围

- 第 2 至 9 节分别处理一般固定范数和非平方范数的改进估计。传到数域时须处理导子和例外参数。对 $\nu^2$ 使用改进界时保留奇类数假设。正文已补引 Yamamoto、Reiter 的单域判据。
- 第 10 至 15 节给出分组素数簇的构造、局部符号选择与欧拉积估计。素数簇中所有跨组乘积同时满足结论。
- 推论 16.1 明列解析估计并限于 $\lambda>8/5$。附录 A 至 C 在普通类特征的情形下推导所需估计。命题 17.1 的有限判据允许例外集。
- 这里的类数上界仍随判别式增长。判据成立的频率没有得到所需下界。

## 单独编译

本目录的 `main.pdf` 由 `main.tex` 生成。复制这一个源文件即可编译。使用完整的 TeX Live 或具备相同宏包的 TeX 发行版，在文件所在目录运行以下命令。

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

也可直接运行 `pdflatex -no-shell-escape -halt-on-error main.tex` 三次，使编号和目录稳定。参考文献已写入正文源文件，无需 BibTeX、联网或其他研究稿。
