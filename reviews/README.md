# Review Evidence（评审证据）

本目录保存课程评审证据。公开快照只保留 review index，用来说明课程为什么进入当前 Open Pilot 状态。

## How To Read Reviews（如何阅读评审）

- 当前状态永远以 `COURSE_STATUS.md` 为准。
- 历史 review 只记录当时判断，不覆盖后续 Human 决策、状态更新或课程修订。
- 如果历史文件中的范围、硬件路线、完成度或发布状态与 `COURSE_STATUS.md` 不一致，以 `COURSE_STATUS.md` 为准。
- 公开快照中的 `REVIEW_LOG.md` 是 public review index；内部完整仓库保留更长的审计索引。

## Public Review Scope（公开评审范围）

Open Pilot 公开快照保留：

| 文件 | 公开目的 |
| --- | --- |
| `reviews/README.md` | 说明如何阅读 review 证据 |
| `reviews/REVIEW_LOG.md` | public review index；由内部 `reviews/PUBLIC_REVIEW_INDEX.md` 导出 |

公开快照不保留详细 per-lesson review、batch integration 流水账或临时本地维护记录。

## Current Open Pilot Rule（当前 Open Pilot 规则）

`v0.5-open-pilot` 是公开反馈版本。它不是正式稳定版，也不是完整教师包。公开反馈主要验证：

- 外部读者是否理解课程入口和目标。
- 教师是否能判断备课路径和硬件准备边界。
- 学生试跑时的概念、接线、上传、日志观察、时间和安全卡点。
- 哪些文档、teacher artifacts 或 feedback templates 需要 post-pilot revision。
- 最小 Pilot use 材料是否足以支持教师备课走查和小范围试跑。
