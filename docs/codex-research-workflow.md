# 用一次 Codex 会话研究问题、写论文并更新网站

在仓库根目录打开 Codex，把下面的提示词连同题目和原始出处一次发给它。整次工作由当前 Codex 会话完成。若已有相关记录，给出项目 ID 或目录。每个新问题使用自己的项目目录。

## 可直接复制的提示词

~~~text
Study this problem in a single Codex session. Keep all work in this session and do not start Pharos or sub-agents. Follow docs/codex-research-workflow.md.

[Paste the exact problem statement and a link or file path to its source.]
Use Qian Feng as the paper author. [Change this name if needed.]
[Optionally specify a time budget, a stopping point, or the model label for the website.]
Build and verify the website locally.

Carry the work through research, verification, a paper draft when the results support one, and the website update. If the original problem remains open, state the strongest justified result and the precise remaining gap. Record the project, progress, and any paper in one Codex experiment for this work. Verify the homepage row, project page, paper page, and downloads before reporting back.
~~~

需要一次完成公开发布时，把提示词中的本地验证指令换成下面这句。

~~~text
After the checks pass, commit this task's changes, push them to main, wait for GitHub Pages to deploy, and verify the live homepage and the new links.
~~~

## 给 Codex 的执行清单

1. **建立项目。** 先检查是否已有同一问题的项目。新问题从 [项目模板](../projects/_template/) 开始，在 `problem.md` 写明原题、假设和出处。保留已有研究记录及链接。
2. **研究与复核。** 查阅可取得的原始文献。记录尝试、反例、边界条件和可复现的计算。在 `research.md` 概括最强结论和仍待解决的缺口，将阶段性证据放在 `progress/` 或 `artifacts/`。区分已给出证明的结论、计算证据和猜想。独立审查和文献优先权没有核定时，明确标注。
3. **归档论文。** 成果足以支撑草稿时，在 `my_paper/<project-id>/<paper-id>/` 保存 `main.tex`、由该源文件编译的 `main.pdf`、`README.md` 和 `paper.json`。核对标题页、PDF 元数据和档案中的作者。需要时补 `STATUS.md`。阶段性成果也可写成论文，范围以完成的证明为准。只有研究记录时，照常登记项目进展即可。
4. **登记网页。** 在 `project.json` 中用一条 `framework: "Codex"` 实验记录关联同次工作的 `progress` 和 `results`。只在确实另有一次实验时新增一行。填入能核实的模型、日期和验证状态，未掌握的用量或费用留空。首页、项目页和论文索引由这些清单生成。字段详见 [项目目录约定](research-projects.md)。
5. **验证本地网站。** 在仓库根目录运行 `npm run check`、`npm run build` 和 `npm test`。核对首页行数与预期一致，项目页能打开关联的进展。有论文时，检查论文索引、详情页以及同版 PDF 与 TeX 的下载。最终回复列出成果、剩余证明缺口以及本地或线上发布状态。
6. **按授权发布。** 用户明确要求公开发布时，只提交本次改动。推送到 `main` 后由 GitHub Actions 部署。确认对应提交的 [部署工作流](https://github.com/foocker/openaimath/actions/workflows/pages.yml) 成功，再检查 [线上首页](https://foocker.github.io/openaimath/) 及本次新增的网页和下载链接。
