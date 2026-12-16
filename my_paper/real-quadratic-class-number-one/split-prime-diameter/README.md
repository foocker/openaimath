**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 10 页**

## 主要结果

固定 $0<\alpha<1$，使用 $(X^\alpha,2X^\alpha]$ 中分裂素数上方的素理想。对 $(X/2,X]$ 内的正基本判别式，文中从所列大筛输入推出，除至多 $O_\alpha(X\exp(-c_\alpha\sqrt{\log X}))$ 个例外外，每个普通理想类都可以用有界个这样的素理想表示，并可使用互异的有理素数。

这一结论包括偶类数。即使任意删去部分素数、从每对共轭理想任选一个方向，只要保留比例固定且超过一半，仍有有界直径。若类数没有小于奇素数 $\ell$ 的素因子，保留比例可降至任意固定的 $r>1/\ell$。

## 适用范围与缺口

保留比例是可用生成元占分裂素数的比例。[主分裂均值问题](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/one-fifth-threshold/)要求估计落在主类中的比例。两者在 $\ell=5$ 时都出现 $1/5$，含义不同。

## 核查记录

对 30,394 个域的属特征与分裂情况做有限核对，其中 17,960 个域的普通类数为偶数。另查小群上定向删选的边界情况。

[属特征及有限群检验](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/diameter-and-genus-checks.json) · [复核脚本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_diameter_and_genus.py) · [幂次尺度笔记](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/power-small-prime-class-diameter.md)

**优先复核**　先复核 Pascadi–Thorner 大筛对本族的适用性及导子重数，再查属特征分离、潜在例外实特征和相邻步长平均。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
