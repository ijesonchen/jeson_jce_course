# Project Collaboration Workflow（项目协作流程）

本文档说明公开快照中的协作模型，不包含内部本地维护操作。

## Core Model（核心模型）

```text
Human 确定范围
Maintainer 定义边界
Author 写作
Reviewer 复审
Author 修订
Maintainer 运行检查
Human 复核 gate
```

公开仓库是反馈和公开快照界面。内部 source repo 是事实源。

## Human Gate（人工确认门）

以下事项需要 Human 确认：

- 阶段变更。
- Frozen Decisions。
- release identity、license、贡献规则和公开范围。
- 新增默认硬件平台或工具链。
- 扩写未授权 Lesson。
- 接受未解决的 Blocker 风险。

## Review Rules（评审规则）

任何有意义的内容变更都应回答：

- 改了什么？
- 影响哪个 Journey / Mission / Lesson？
- 是否改变学生任务？
- 是否改变硬件、电源、接线、无线、本地服务或安全边界？
- 是否涉及学生隐私或课堂数据？
- 运行了哪些检查？

## Public Contribution Flow（公开贡献流程）

```text
GitHub Issue / PR proposal
  -> Maintainer review
  -> 采纳的改动导回内部 source repo
  -> 内部 review / check
  -> 下一次 public snapshot
```

不要把 GitHub PR 的 merge 按钮当作课程正文的最终事实源。被采纳的公开贡献会保留贡献记录，并通过下一次公开快照发布。

## Checks（检查）

公开快照检查：

```bash
python3 workflow/checks/docs-check.py --public
```

详细发布执行流程由内部 source repo 维护。
