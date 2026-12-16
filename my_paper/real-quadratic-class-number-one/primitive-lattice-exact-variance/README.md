**Real quadratic class number project · 2026 年 12 月 16 日 · 英文稿 5 页**

## 主要结果

在二维幺模格空间上取 Haar 概率，沿对角流记录本原向量在给定区域内的占用时间 $Z_T$。稿件通过展开向量对，写出方差增长率的积分核和绝对收敛的 zeta 级数。

对乘积截断 $0<|xy|\le c<1/2$，方差增长率严格小于均值增长率 $2c/\zeta(2)$。当 $c$ 趋零时，首个修正项为 $c^2\log c$ 量级。增长率不依赖坐标比对数方向所取的固定归一化光滑函数。

## 适用范围与缺口

这里的平均取遍随机格。若要用于[算术小理想的二阶矩](https://foocker.github.io/openaimath/projects/real-quadratic-class-number-one/papers/logarithmic-small-ideals/)，还需将结果转移到一族闭测地线上，并控制观察长度和光滑化代价。

## 核查记录

用 100,000 个样本对照四个截断值下的均值和方差。随机模拟及浮点误差只作为诊断。

[模拟与级数对比](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/primitive-lattice-variance-checks.json) · [计算代码](https://github.com/foocker/openaimath/blob/main/projects/real-quadratic-class-number-one/artifacts/check_primitive_lattice_variance.py)

**优先复核**　核查有向与无向本原向量的二倍因子、积分核在端点的控制、级数交换次序与锐截断的逼近。

研究稿尚未经独立审查，实二次域类数一的无穷性仍未解决。
