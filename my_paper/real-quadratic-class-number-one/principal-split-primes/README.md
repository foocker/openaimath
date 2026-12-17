# 两个主分裂素数与最小其他非惰性素数

*Two principal split primes and the least other noninert prime in real quadratic fields*

Qian Feng · 8 页 · 2026 年 12 月 17 日整理

在实二次域中，分裂素数上方的两个素理想互为共轭。本文要求指定的两个有理素数都分裂成主素理想，同时让其他小素数全部惰性。

## 构造的量词

定理 1.1 表明，对每个固定的 $0<\alpha<1$，可以选定常数 $c_\alpha>0$ 和一个素数 $p\ne5$，使得对任意大的某些 $Z$，至少有 $(\log Z)^\alpha$ 个不同的正基本判别式 $D\le Z$ 同时满足两项条件。

1. 素数 5 与 $p$ 均分裂成主素理想。
2. 其余不超过 $c_\alpha\log\log Z$ 的有理素数均惰性。

第 2 节给出局部条件、筛选和主性证明，最后核对构造所得判别式的不同性。若 $q$ 为 5 与 $p$ 以外最小的非惰性素数，范数小于 $q$ 的每个整理想都是主理想。

## 假设与结论范围

- 第二个素数可依赖于 $\alpha$，一旦选定便沿所得无界尺度序列保持不变。结论不覆盖每个充分大的 $Z$。
- 构造使用文中列出的素数分布估计，其中包括 Banks、Freiberg 与 Maynard 的筛法输入。
- $q$ 的下界只有双对数量级，尚不能保证每个理想类都有范数低于 $q$ 的代表。

## 单独编译

本目录的 `main.pdf` 由 `main.tex` 生成。复制这一个源文件即可编译。使用完整的 TeX Live 或具备相同宏包的 TeX 发行版，在文件所在目录运行以下命令。

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

也可直接运行 `pdflatex -no-shell-escape -halt-on-error main.tex` 三次，使编号和目录稳定。参考文献已写入正文源文件，无需 BibTeX、联网或其他研究稿。
