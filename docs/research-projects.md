# 项目目录约定

## 论文目录

论文统一保存在 `my_paper/<project-id>/<paper-id>/`，以 `paper.json` 关联问题项目。每篇包含 `main.pdf`、`main.tex`、`README.md`，可另附 `STATUS.md`。Markdown 说明在独立论文页排版；PDF 支持打开、预览和下载，TeX 下载保留完整源文件。项目页自动聚合所属论文，`/papers/` 提供总索引。研究证据仍放项目的 artifacts，避免把论文重复维护在两个目录。更多见 `my_paper/README.md`。

一个问题一个目录，位于 `projects/<id>/`。复制 `_template` 到新目录，将 `project.example.json` 改为 `project.json`，填写与目录名一致的 `id`。模板自身不会出现在网站上。

## 内容

- `project.json`：标题、学科、来源、日期、原问题状态、当前运行状态、标签、实验数组和公开材料清单。
- `problem.md`：固定问题原文，条件和来源完整保留。
- `research.md`：当前研究卡片；概括最强结论、证据、关键缺口和停止原因。
- `progress/YYYY-MM-DD-标题.md`：按事件追加进展，不覆盖旧实验结论。网页按日期及文件名倒序展示；同日需要严格排序时可在标题前添加序号。
- `artifacts/`：在 JSON 的 `artifacts` 数组中列出要公开的 PDF、TeX、证明、数据及说明。构建只发布明确列出的材料和上述 Markdown，不遍历发布项目私有文件。
- `usage.json`：可选；保存用量来源、采集时间、统计范围、角色拆分、费用状态。不要放 API key、认证文件或原始会话中的私密信息。

## 实验

每次更换模型、框架或配置都追加实验。使用当前示例中的字段：`id`、`label`、`start`、`end`、`model`、`framework`、`mainAgents`、`workers`、`effort`、`status`、`note`。时间使用北京时间，并注明只精确到日期的历史记录。未结束时 `end` 为 null。

## 用量

当前示例用量来自 `pharos usage real-quadratic-class-number-one --json`，包含 6.2 和 6.3 历史会话。`tokens.total` 是四个角色之和，`total_tokens=input_tokens+output_tokens`，`cached_input_tokens` 已包含在输入中。构建检查这些等式。

`cost_usd=null` 表示没有实际账单金额，不代表免费。未建立定价快照之前不估算费用。若增加估算字段，应保存供应商、模型、定价日期、缓存单价、币种及计算公式，并与实际账单分栏。

## 运行与发布

`npm run dev` 监听 127.0.0.1:5178。默认站点前缀为 `/openaimath/`。`npm run build` 校验论文库、项目清单和用量，复制公开材料并生成静态页面。`npm run preview` 在 4178 端口预览。根路径部署可设环境变量 `SITE_BASE=/` 后构建。

项目支持静态独立链接与 Markdown 数学排版；`/library/` 保留原论文阅读器。历史首页的论文 query 链接会跳转到论文库。部署仍通过已有 deploy 命令，必须由操作者明确要求后执行。
