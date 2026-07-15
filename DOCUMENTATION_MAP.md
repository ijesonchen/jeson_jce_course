# Repository Documentation Map（仓库文档地图）

本文档是仓库级文档地图。它回答“不同读者应该从哪里开始”，不替代 `README.md` 的入口职责，不替代 `COURSE_STATUS.md` 的阶段判断，也不替代 `PROJECT_CONTEXT.md` 的冻结决策。

## Start Here（从这里开始）

| 读者 | 入口 | 目的 |
| --- | --- | --- |
| 首次阅读者 | `README.md`、`docs/00-Course-Overview.md` | 了解课程目标、当前状态和阅读路径 |
| 公开反馈参与者 | `OPEN_PILOT.md`、`PILOT_USE_GUIDE.md`、`FEEDBACK.md`、`COURSE_STATUS.md` | 理解 Open Pilot 边界，并提交可复盘的阅读、备课或试跑反馈 |
| 外部贡献者 | `CONTRIBUTING.md`、`PROJECT_CONTEXT.md`、`docs/03-Hardware-Kit.md` | 了解哪些反馈和小修可接受，哪些范围需要先经 Maintainer / Human gate |
| 课程规划者 | `PROJECT_CONTEXT.md`、`docs/01-Blueprint.md` | 理解冻结决策、Foundation 结构和 Journey / Mission 关系 |
| 作者 / Editor | `AGENTS.md`、`workflow/Authoring-Guide.md`、`workflow/PROJECT_WORKFLOW.md` | 按启动规则和课程规则写 Journey、Mission、Lesson，并遵守 review-revise 流程 |
| 教师 / pilot reviewer | `PILOT_USE_GUIDE.md`、`docs/05-Teacher-Trial-Guide.md`、`trial-packages/v0.5-open-pilot/README.md`、`docs/03-Hardware-Kit.md`、`docs/04-ESP32-Arduino-IDE-Quickstart.md` | 判断 ready-for-pilot 状态、硬件准备、风险和试用边界 |
| Maintainer Agent | `AGENTS.md`、`workflow/PROJECT_WORKFLOW.md`；内部完整仓库另读 maintainer handover | 恢复上下文、遵守多 agent workflow、避免误切阶段 |

## Source Of Truth（权威来源）

| 文件 | 职责 | 注意 |
| --- | --- | --- |
| `PROJECT_CONTEXT.md` | 保存课程 Vision、First Principles、Frozen Decisions 和长期边界 | 修改前必须确认不改变 Frozen Decisions |
| `COURSE_STATUS.md` | 当前阶段、完成证据、gate、开放问题和下一步规则 | 判断当前状态时优先读它 |
| `LICENSE` | 项目拆分许可证 | 文档 / 课程内容为 `CC BY-SA 4.0`；代码 / sketch / scripts 为 `MIT` |
| `THIRD_PARTY_NOTICES.md` | 第三方工具、库、硬件平台和 API 说明 | 不替代第三方自身许可证 |
| `docs/00-Course-Overview.md` | Why：为什么设计这门课，学生应形成什么工程世界观 | 不作为完成度表 |
| `docs/01-Blueprint.md` | What：Foundation 如何由 Journey、Mission、Lesson 组织 | Candidate / architecture 表不等于当前完成状态 |
| `workflow/Authoring-Guide.md` | How to write：如何写可教、可 review、可迭代的 Mission / Lesson | 这是课程写作规则，归入 workflow 是为了和协作流程集中维护 |
| `workflow/PROJECT_WORKFLOW.md` | How to collaborate：Human + Agent 如何分工、review、revise、check | 不承载课程理念正文 |

## Open Pilot Materials（公开试用材料）

| 文件 | 职责 | 注意 |
| --- | --- | --- |
| `OPEN_PILOT.md` | Open Pilot / Public Feedback Release 说明，定义公开反馈目的、范围、使用方式和发布 / 同步检查 | 不声明稳定版本，也不替代 `COURSE_STATUS.md` |
| `PILOT_USE_GUIDE.md` | Pilot use 操作指南，说明试用模式、试用范围选择、证据收集和停止条件 | 不代表真实 Pilot use 已经发生 |
| `FEEDBACK.md` | 公开反馈指南和模板 | 要求成人汇总或脱敏学生反馈，不收集学生 PII、真实网络信息或内部路径 |
| `CONTRIBUTING.md` | 外部 issue / PR 边界、可接受贡献类型和不接受范围 | 不授权修改 Frozen Decisions、扩写未授权 Lesson 或引入新默认硬件路线 |
| `trial-packages/v0.5-open-pilot/README.md` | Open Pilot 最小试用包 manifest | 只引用材料，不复制 Lesson 正文，也不替代完整教师包 |
| `workflow/public-export-manifest.txt` | 公开快照白名单 | 只导出列入 manifest 的路径 |
| `workflow/checks/docs-check.py` | 公开快照检查入口 | public snapshot 使用 `python3 workflow/checks/docs-check.py --public` |

## Course Artifacts（课程产物）

| 目录 | 内容 |
| --- | --- |
| `journeys/` | J1-J5 的学习旅程结构 |
| `missions/` | 每个 Journey 下的 Mission brief / 实验规格 |
| `lessons/` | 已完成的课程小节正文 |
| `docs/03-Hardware-Kit.md` | 推荐硬件、教师预配置材料、安全边界和 Mission 用途标注 |
| `docs/04-ESP32-Arduino-IDE-Quickstart.md` | 教师 / 助教使用 ESP32 + Arduino IDE 的最小准备流程 |
| `docs/05-Teacher-Trial-Guide.md` | 教师 / 助教进行小范围试用的课前检查、课堂节奏和复盘模板 |

`docs/` 只保留扁平的课程说明和课程支持文档；历史 gate evidence、review archive、文档地图和介绍素材不放在 `docs/` 子目录中。

当前 completion scope 以 `COURSE_STATUS.md` 为准：J1-J5 主线 Lesson 已完成，10 个 EX Mission 已按单节探索任务完成；最小 Pilot use 材料已准备，真实试用尚未发生。改变 EX Mission 的单节探索形态需 Human 另行授权。

## Stage Evidence（阶段证据）

| 文件 | 当前定位 |
| --- | --- |
| `reviews/REVIEW_LOG.md` | 公开快照中是 public review index；内部完整仓库中是长期审计索引 |

## Public Workflow Scope（公开工作流范围）

Open Pilot 公开轻量 workflow：

- `AGENTS.md`
- `workflow/README.md`
- `workflow/Authoring-Guide.md`
- `workflow/PROJECT_WORKFLOW.md`
- `workflow/checks/docs-check.py`
- `workflow/public-export-manifest.txt`

不公开内部维护文件：maintainer handover、owners、change template、hooks、release automation scripts 和详细操作流水。

## References（参考材料）

| 文件 / 目录 | 用途 | Source-of-truth 边界 |
| --- | --- | --- |
| internal maintainer handover | 内部完整仓库的新 Maintainer 会话交接、历史 milestone、当前覆盖提示词 | 内部维护文件，不进入公开快照 |
| internal release operations guide | 内部 Maintainer 的公开仓库维护 how-to：导出 public snapshot、同步 GitHub public repo、导入 GitHub PR patch | 内部操作文档，不进入公开快照；公开仓库只保留轻量 workflow |
| internal historical reviews | v0.3 / v0.5 等历史 review | 内部完整仓库保留；公开快照只保留 public-safe 摘要 |
| `references/teacher-artifacts/` | J4-M3 / J4-M4 等教师预配置 artifact、contract 和 sketch | 需要和 `docs/03-Hardware-Kit.md` 的 teacher artifact 表一起看 |

## Reviews（评审）

| 类型 | 说明 |
| --- | --- |
| `reviews/REVIEW_LOG.md` | 公开快照中的 public review index；内部完整仓库中的长期索引 |
| internal detailed reviews | 内部完整仓库保留；不进入 public snapshot |

Open Pilot 公开快照只保留 public-safe review index，具体见 `reviews/README.md` 和 `workflow/public-export-manifest.txt`。详细 lesson / batch review 和临时本地维护记录不进入公开材料。

## Human Confirmation Items（人工确认事项）

以下事项不要在未确认前自动执行：

- 正式启动实际 Pilot use。
- 执行 GitHub 发布、打 tag 或改变公开仓库可见性。
- 修改 release identity、许可证、版权归属、贡献条款、反馈渠道或公开范围。
- 正式启动实际 Pilot use，或把一次小范围试用扩大为稳定教师包。
- 重写内部历史 gate review 内容。
- 合并或拆分 `PROJECT_CONTEXT.md`、`docs/00-Course-Overview.md`、`docs/01-Blueprint.md`。
- 让 Raspberry Pi、Arduino / Pico、MicroPython 或摄像头进入 Foundation 默认主线。

## Do Not Infer（不要推断）

- 不要从内部历史 review 推断 J3-J5 仍未完成；当前完成态见 `COURSE_STATUS.md`。
- 不要从 ready-for-pilot 或试用材料已准备推断真实 Pilot use 已经开始；实际试用仍需单独确认和记录。
- 不要从 `OPEN_PILOT.md` 推断 GitHub 发布已经完成；它说明 Open Pilot 发布准备和公开边界，实际 public repo / tag 仍需单独执行。
- 不要把历史 review 中的旧硬件路线或旧年龄口径当成当前规则。
- 不要把某个硬件库存项自动升级成默认 Lesson 必备器材。
