**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 11 页**

## 主要结果

普通理想类群中，记 $G_D[5]$ 为被 5 消去的子群。稿件引用 Pagano 的配对三次式格点估计 C.18(i)，给出下列加强界，其中 $D$ 遍历正基本判别式。

$$
\sum_{1<D\le X}|G_D[5]|\ll X.
$$

每个群至少含有单位元，因此总量的幂次和对数阶都达到可能的最小量级。进一步，五秩至少为 $m$ 的域数为 $O(5^{-m}X)$。与[先前的对数幂上界](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/average-five-torsion/)相比，关键进展在于同时保留实判别式约束和重叠素数处多一位的同余信息。

## 适用范围与缺口

隐常数没有小到足以推出正比例的类数与 5 互素。只控制五阶扭结，也无法排除其他素因子。

## 核查记录

重新运行精确算术检查，与存档一致。包含 216,708 次局部提升，30,000 组格向量和 30,000 组迹关系。对 $1<D\le100000$ 的 30,394 个域，五阶扭结总量为 34,690，其中 1,074 个域的类数被 5 整除。

[局部算术与类群统计](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/bounded-five-torsion-checks.json) · [复核脚本](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_bounded_five_torsion.py)

**优先复核**　核对外部定理中的欧氏最小值、原始参数范围和格点变换。再检查两条带符号关系的重数、重叠素数一次整除时的提升、实子水平集以及最后的绝对收敛。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
