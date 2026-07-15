# Junior Computer Engineering（少年计算机工程）

Build Engineers, Not Tool Users.

用智能硬件帮助中学生理解计算机工程系统，培养观察、建模、实验、调试和解决真实问题的工程师思维。

本项目是一套面向 12-18 岁中学生的长期计算机工程启蒙课程。学生通常已经接触过 Python、C++、Scratch、JavaScript、图形化机器人编程或类似环境中的一部分，想要入门智能硬件、传感器、嵌入式系统和真实工程问题。

课程最重要的目标不是让学生学会某块开发板或某个 API，而是培养工程师思维：观察真实系统，提出问题，建立模型，收集证据，定位故障，并逐步改进设计。

## Current Status（当前状态）

| 项目 | 状态 |
| --- | --- |
| 当前版本 | `v0.5-ready-for-pilot` |
| 当前阶段 | Ready for pilot |
| 公开反馈版 | `v0.5-open-pilot`，已通过 GitHub clean snapshot 公开 |
| 许可证 | 课程文档 `CC BY-SA 4.0`；代码、sketch、脚本 `MIT` |
| 课程正文 | J1-J5 主线 Lesson 与 exploration Mission 已完成 |
| 已完成范围 | Foundation 课程正文已补齐 |
| 未纳入完成态 | 完整教师包、真实 Pilot use；后续范围变化仍需 Human 另行授权 |
| Pilot use | 最小试用材料已准备；真实试用尚未开始 |

## Start Here（从这里开始）

| 读者 | 建议入口 |
| --- | --- |
| 首次阅读者 | `DOCUMENTATION_MAP.md`、`docs/00-Course-Overview.md` |
| 公开反馈参与者 | `OPEN_PILOT.md`、`PILOT_USE_GUIDE.md`、`FEEDBACK.md` |
| 外部贡献者 | `CONTRIBUTING.md` |
| 课程规划者 | `PROJECT_CONTEXT.md`、`docs/01-Blueprint.md` |
| 作者 / Reviewer | `AGENTS.md`、`workflow/README.md`、`workflow/Authoring-Guide.md` |
| 教师 / pilot reviewer | `PILOT_USE_GUIDE.md`、`docs/05-Teacher-Trial-Guide.md`、`trial-packages/v0.5-open-pilot/README.md` |
| Maintainer Agent | `AGENTS.md`、`workflow/PROJECT_WORKFLOW.md`；内部完整仓库另有 maintainer handover |

## Public Feedback（公开反馈）

本项目以 Open Pilot / Public Feedback Release 形式在 GitHub 公开收集反馈。公开版本采用 `v0.5-open-pilot`，以干净 public snapshot 发布，不同步内部 Git 历史。

公开反馈不等于继续扩写课程正文，也不等于已经完成独立教师试用。反馈应聚焦入口是否清楚、教师能否备课、硬件是否能复现、学生卡点在哪里，以及哪些安全或隐私边界需要补充。

GitHub Issues 是默认反馈入口；PR 可以作为 proposal。被接受的 PR 先导回内部 source repo，经过 review / check 后，再通过下一次公开快照发布。

## Course Map（课程地图）

| 区域 | 内容 |
| --- | --- |
| `journeys/` | J1-J5 学习旅程 |
| `missions/` | Mission brief / 实验规格 |
| `lessons/` | Lesson 正文 |
| `docs/03-Hardware-Kit.md` | 硬件清单、安全边界和 Mission 用途 |
| `docs/04-ESP32-Arduino-IDE-Quickstart.md` | ESP32 + Arduino IDE 最小准备流程 |
| `docs/05-Teacher-Trial-Guide.md` | 教师小范围试用准备、课堂执行和复盘指南 |
| `trial-packages/v0.5-open-pilot/` | Open Pilot 试用包 manifest |

课程正文与主要文档以 Markdown 为主；teacher artifacts、workflow checks 和 hooks 是配套支持文件。`README.md` 只作为入口，不承载课程设计讨论。

## Collaboration Model（协作模型）

本课程由 Human 和 Agent 交互协作完成。Human 负责阶段 gate、范围变化、Frozen Decisions、release identity 和 Pilot use 批准；Agent 负责在限定范围内执行 Author → Review → Revise → Check、维护 summary 和状态留痕。

任何从 `Ready for pilot` 进入实际 `Pilot use`、执行后续 GitHub 同步 / tag、或更改许可证 / 贡献条款的动作，都必须由 Human 明确批准。
