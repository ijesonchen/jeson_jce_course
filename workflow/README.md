# Workflow Overview（工作流概览）

本目录保存课程协作与发布流程。Open Pilot 公开快照只公开轻量 workflow：

- Human gate：Human 决定阶段推进、Frozen Decisions、license、release 和公开范围。
- Author -> Review -> Revise -> Check：任何正文或规则变更都先写作、再复审、再修订、再检查。
- Markdown-primary：课程正文、状态说明、review summary 以 Markdown 为主。
- Issue-first contribution：公开 GitHub PR 是 proposal；被接受的改动先导回内部 source repo，经过 review/check 后再通过公开快照发布。

## Public Workflow Files（公开工作流文件）

| 文件 | 公开定位 |
| --- | --- |
| `AGENTS.md` | 公开快照中的轻量 agent guide；由内部 `PUBLIC_AGENTS.md` 导出 |
| `COURSE_STATUS.md` | 公开快照中的短状态页；由内部 `PUBLIC_COURSE_STATUS.md` 导出 |
| `workflow/Authoring-Guide.md` | 写 Journey、Mission、Lesson 的课程规则 |
| `workflow/PROJECT_WORKFLOW.md` | 公开快照中的轻量协作模型；由内部 `workflow/PUBLIC_PROJECT_WORKFLOW.md` 导出 |
| `workflow/checks/docs-check.py` | 内部和公开快照的 Markdown / 路径基线检查 |
| `workflow/public-export-manifest.txt` | 公开快照允许导出的路径白名单 |

## Internal-Only Workflow Files（内部专用工作流文件）

以下内容用于内部维护，不进入公开快照：

- maintainer handover
- owners / change template
- local Git hooks
- internal release automation tools
- detailed public release operations guide
- 详细 per-lesson review 和临时本地维护记录

内部 release how-to 记录 Maintainer 如何从 source repo 导出 public snapshot、同步 GitHub public repo、导入 GitHub PR patch。它不进入 public export；公开参与者只需要阅读 `README.md`、`OPEN_PILOT.md`、`FEEDBACK.md`、`CONTRIBUTING.md` 和本目录中的 public workflow 文件。
