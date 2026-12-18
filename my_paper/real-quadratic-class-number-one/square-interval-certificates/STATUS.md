# 平方区间中的类数一实二次域有限证书：状态

候选计算札记。不是类数一无穷性论文。

## 已复核范围

- $2\le n\le63$：Python 标准库复核了62个素判别式和175个主理想范数证书。
- $64\le n\le10^6$：从项目现有 C++ verifier 重新编译，逐行验证999,937行 CSV。输出为 `Verified all 999937 intervals for 64 <= n <= 1000000.`
- 数据文件 SHA-256：`01aa75f8f6bd45bb359b20ed5aba44abb9f160716f334013a5e884d95730ba1e`。

## 证明边界

结果只涉及列出的有限范围。未证明所有充分大的平方区间都包含类数一判别式，未证明类数一实二次域有无穷多个。项目中短区间筛和渐近候选族的比例估计仍有缺口，没有纳入本文结论。

## 文献及发表判断

Stephens–Williams 1988 已有 GRH 辅助的类数一算法，并报告了素判别式至 $10^9$ 的计算及若干长区间。本文不主张算法或一般类数一计算首创。是否有发表价值取决于平方区间覆盖这一具体有限结果及独立审阅后的新颖性判断。当前建议保留为补充计算札记，先不作为解决原问题的主线论文。

## 重现命令

从仓库根目录执行：

```powershell
python openaimath/my_paper/real-quadratic-class-number-one/square-interval-certificates/replication/verify_small.py
clang++ -std=c++17 -O3 -Wall -Wextra -pthread openaimath/my_paper/real-quadratic-class-number-one/square-interval-certificates/replication/verify_large.cpp -o verify-square-intervals.exe
./verify-square-intervals.exe openaimath/my_paper/real-quadratic-class-number-one/square-interval-certificates/replication/certificates-64-to-1000000.csv 6
```
