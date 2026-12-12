# 研究论文档案

论文按原始研究项目归档，再按论文分目录。网站自动读取 `paper.json`；`_archive` 保留迁移前文件，不发布到网站。

```text
my_paper/
  real-quadratic-class-number-one/
    average-five-torsion/
      paper.json     标题、日期、模型、来源、状态
      main.pdf       归档 PDF
      main.tex       单文件完整 TeX
      README.md      网页可阅读说明
      STATUS.md      可选的证明状态原文
    gaussian-fluctuations/
    weight-one-hecke/
    coprime-to-six/
    mod-two-hecke/
    principal-split-primes/
  _archive/flat-2026-12-12/   原平铺文件
```

前五篇由 gpt-6.2-astra 产出；操作者报告整批研究花费人民币 1200 元，未分摊到单篇，不含 6.3 续跑。最新五阶扭结短文由 gpt-6.3-astra 产出。

旧论文 PDF 来自原 my_paper 归档，TeX 来自 Pharos 保存的当前主文件与章节；当前源目录 PDF 与旧归档 PDF 不同，版本对应关系尚待逐页确认。网页逐篇保留该说明。TeX 已展开章节引用，无需原 Pharos 工作目录。

新增论文在所属项目目录下新增论文目录，复制现有 `paper.json` 并修改 ID、标题、模型与状态。PDF/TeX/Markdown 为必填文件；不得以空文件代替缺失材料。
