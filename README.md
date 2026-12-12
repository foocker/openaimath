<h1 align="center">OpenAI Math · 数学研究日志</h1>

<p align="center">从一个数学问题出发，记录 AI 尝试过的方法、得到的结果和仍待证明的部分。</p>

<p align="center">
  <a href="https://foocker.github.io/openaimath/"><strong>在线阅读</strong></a> ·
  <a href="https://foocker.github.io/openaimath/projects/">研究项目</a> ·
  <a href="https://foocker.github.io/openaimath/papers/">论文草稿</a> ·
  <a href="https://foocker.github.io/openaimath/library/">OpenAI 论文库</a>
</p>

## 从这里开始

- **跟读一个问题**　从[实二次域类数一问题](projects/real-quadratic-class-number-one/research.md)看候选结果、验证范围和研究暂停的原因。
- **查找论文**　在[论文库](https://foocker.github.io/openaimath/library/)按学科或关键词检索，查看英文摘要、PDF、BibTeX 和 Lean 形式化范围。
- **看中文讲解**　[黎曼 ζ 函数的零点排除区域](https://foocker.github.io/openaimath/explainers/riemann-zero-free/) · [低余秩情形下的 BSD 公式](https://foocker.github.io/openaimath/explainers/bsd-low-corank/)

## 本地运行

使用 Node.js 22 或更高版本，在仓库根目录运行以下命令。构建站点和同步论文库还需要 Python 3.10+。

```sh
npm ci
npm run dev
```

打开 <http://127.0.0.1:5178/openaimath/>。论文索引和摘要随仓库提供，打开上游 PDF 时需要联网。

## 添加研究记录

每个问题有一个独立目录。复制 [项目模板](projects/_template/) 到 `projects/<id>/`，将 `project.example.json` 改名为 `project.json`。目录名和文件中的 `id` 须一致，只用小写英文字母、数字和连字符。

| 内容 | 保存位置 |
| --- | --- |
| 原问题与来源 | `problem.md` |
| 当前结论、证据与缺口 | `research.md` |
| 按日期追加的研究进展 | `progress/` |
| 论文草稿、TeX 与 PDF | `my_paper/<id>/<paper-id>/` |

在 `project.json` 的实验记录中关联进展和论文。首页的成果栏只收录具有 TeX 和 PDF 的新成果，其余进展可从材料栏阅读。

[一次 Codex 会话的研究与发布流程](docs/codex-research-workflow.md) · [项目目录说明](docs/research-projects.md) · [论文归档指南](my_paper/README.md) · [中文术语说明](docs/terminology.md)

<details>
<summary><strong>构建、测试与发布</strong></summary>

| 任务 | 命令 |
| --- | --- |
| 同步上游论文索引 | `npm run sync` |
| 检查 Astro 项目 | `npm run check` |
| 校验数据并构建到 `dist/` | `npm run build` |
| 预览构建结果 | `npm run preview`，打开 [本地预览](http://127.0.0.1:4178/openaimath/) |
| 检查研究页面、论文库和视频 | `npm test` · `npm run test:library` · `npm run test:explainers` |

浏览器测试前先构建站点。若缺少 Chromium，运行 `npx playwright install chromium`。

默认站点路径为 `/openaimath/`。部署到域名根目录时，将环境变量 `SITE_BASE` 设为 `/`。推送 `main` 后由 GitHub Actions 构建并发布 Astro 网站，不再维护 `gh-pages` 分支。GitHub Pages 的 Source 应设为 GitHub Actions。

</details>

---

本站为独立中文研究日志。论文库收录的原文与引用来自 [openai/math](https://github.com/openai/math)，沿用[上游许可证](public/data/UPSTREAM-LICENSE.txt)。
