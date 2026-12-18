# 平方区间中的类数一实二次域有限证书

*Certified Class-Number-One Fields in Square Intervals up to $10^6$*

这篇计算札记给出一个有限结论。对每个整数 $2\le n\le10^6$，都显式给出正基本判别式 $D$，满足

$$n^2<D<(n+1)^2,\qquad h_D=1.$$

前62个区间使用素判别式和小范数主理想证书。其余999,937个区间使用 $D=3p$，其中 $p\equiv3\pmod4$ 为素数。小区间复核程序可用 `--output` 导出175个素范数生成元证书。大区间每行数据由独立 C++ 验证器检查素性、有限特征和上界和连分数首解下界，整个证明不使用浮点近似。验证结果为

```text
Verified 62 intervals, 2 <= n <= 63, with 175 prime norm witnesses.
Verified all 999937 intervals for 64 <= n <= 1000000.
```

数据及复核程序在 `replication/`。CSV 的 SHA-256 为 `01aa75f8f6bd45bb359b20ed5aba44abb9f160716f334013a5e884d95730ba1e`。编译与运行命令见 `STATUS.md`。

这只是覆盖到 $10^6$ 的有限定理，不说明更大的每个平方区间仍有类数一域，也不蕴含类数一域有无穷多个。文中列出 Stephens–Williams 的早期大范围计算作为相关工作，不主张算法或类数一计算的优先权。正文和全部计算论证仍待数论同行独立审阅。
