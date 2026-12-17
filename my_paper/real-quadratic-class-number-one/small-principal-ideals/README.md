# 素数判别式实二次域中的小主理想

*Small principal ideals in real quadratic fields of prime discriminant*

Qian Feng · 6 页 · 2026 年 12 月 17 日整理

在 $X<p\le2X$ 且 $p\equiv1\pmod4$ 的素数中等概率选取 $p$。对本原主理想 $\mathfrak a=(\beta)$，把 $\tfrac12\log|\beta/\bar\beta|$ 按基本单位的对数周期取代表元，再除以 $\log p$ 并减去 $1/4$，得到位置 $s_p$。

## 局部计数

固定 $0<b<1/20$，只观察 $0<s_p\le b$ 的片段。以 $s_p$ 为横坐标，以 $(N\mathfrak a)\log p/\sqrt p$ 为纵坐标。定理 1 说明，不相交有界半开矩形中的点数联合收敛到相互独立的泊松变量，均值为相应面积的 $12/\pi^2$ 倍。

第 2 至 3 节把理想计数化为连分数片段的分母计数。定理 2 描述固定重数及其临界过渡。定理 3 处理增长的重数，当 $T\to\infty$ 且 $\log T=o(\log X)$ 时，范数上限 $\sqrt p/T$ 下的样本最大计数渐近于 $b\log X/\log T$。

## 假设与结论范围

- 泊松极限的随机性来自在指定区间与同余类内选取素数判别式。计数对象限于本原主理想。
- 定理 2 和定理 3 对 $T$、重数及片段长度的假设不同。临界区不能用固定参数的极限式直接替代。
- 单位周期的这一小段不能决定完整调节子，因而未给出类数一的无穷性。

## 单独编译

本目录的 `main.pdf` 由 `main.tex` 生成。复制这一个源文件即可编译。使用完整的 TeX Live 或具备相同宏包的 TeX 发行版，在文件所在目录运行以下命令。

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

也可直接运行 `pdflatex -no-shell-escape -halt-on-error main.tex` 三次，使编号和目录稳定。参考文献已写入正文源文件，无需 BibTeX、联网或其他研究稿。
