# Pilot Use Guide（试用指南）

本文档说明 `Junior Computer Engineering` 如何从 `ready for pilot` 进入真实试用。它不是正式稳定版说明，也不是完整教师包；它的作用是让 Maintainer、教师和公开反馈参与者用同一套边界选择试用范围、收集证据并反馈问题。

## Current Status（当前状态）

| 项目 | 状态 |
| --- | --- |
| 课程阶段 | Ready for pilot |
| 公开反馈版本 | `v0.5-open-pilot` |
| 课程正文 | J1-J5 主线 Lesson 已补齐；10 个 EX Mission 已完成 |
| 默认硬件 | ESP32 + Arduino IDE |
| 当前不是 | 稳定版、完整教师包、推广材料、商业课包 |

真实 Pilot use 只有在 Human 明确确认试用范围和执行时间后才启动；当前材料用于小范围准备、试用选择和反馈证据收集。不要把第一次试用理解为完整跑完全课程，也不要在没有证据的情况下扩写新的 Lesson。

## Trial Modes（试用模式）

| 模式 | 适合对象 | 建议范围 | 是否需要学生 |
| --- | --- | --- | --- |
| 只读 review | 教师、课程设计者、工程师 | 入口文档、Blueprint、Hardware Kit、1-3 个 Lesson | 否 |
| 教师备课走查 | 教师 / 助教 | 选 1 个 Mission 或 1-3 个 Lesson | 否 |
| Maintainer 陪同小范围试跑 | 教师 + 少量学生 | 选 1 节 Lesson 或一个短 Mission 片段 | 是 |
| 独立教师试用 | 有经验教师 | 先选低硬件复杂度 Lesson | 可选 |

第一次真实试跑建议优先选择 J1 / J2 / J3 的单板、低风险 Lesson。J4 / J5 的通信、无线、本地控制和系统集成 Lesson 可以试用，但必须先完成对应 teacher artifact、known-good 日志和 fallback 路径检查。

## Choosing a Trial Scope（如何选择试用范围）

优先选择能回答明确问题的最小范围。

| 试用问题 | 推荐范围 | 不建议一开始做什么 |
| --- | --- | --- |
| 入口和文档是否清楚 | `README.md`、`DOCUMENTATION_MAP.md`、`OPEN_PILOT.md`、`FEEDBACK.md` | 直接改课程正文 |
| 老师能否准备硬件 | `docs/03-Hardware-Kit.md`、`docs/04-ESP32-Arduino-IDE-Quickstart.md`、1 个 Lesson | 同时准备多个复杂 Mission |
| 学生能否理解 Output / Input | `J1-M1-L1`、`J1-M2-L1`、`J2-M1-L1`、`J2-M2-L1` 中选 1-2 节 | 加入无线、网页或多设备 |
| 学生能否理解 Transform | `J3-M1-L1` 或 `J3-M2-L1` | 一次引入多个规则或阈值 |
| exploration 是否可作为支线入口 | 任一 EX Mission | 未确认证据前改变 EX 范围 |

试用范围应写清楚：

- 试用的 Journey / Mission / Lesson ID。
- 是否真实学生参与。
- 预计时长和分组方式。
- 使用的硬件、模块和 teacher artifacts。
- 试用想验证的 1-3 个问题。

## Pre-trial Checks（试用前检查）

试用前至少完成以下检查：

1. 阅读 `COURSE_STATUS.md`，确认当前完成态和延后事项。
2. 阅读 `docs/03-Hardware-Kit.md`，确认器材、数量、备用件和安全边界。
3. 阅读 `docs/04-ESP32-Arduino-IDE-Quickstart.md`，完成 Board / Port / Serial Monitor smoke test。
4. 阅读目标 Lesson，确认本节唯一核心变量、硬件接法、预期输出和 fallback。
5. 如果使用 J4 / J5，确认 teacher artifacts、角色标签、known-good 日志和断网 / 失败 fallback。
6. 阅读 `FEEDBACK.md`，确认隐私、脱敏和反馈格式。

如果任何一项不能确认，先做教师备课走查，不进入真实学生试跑。

## What to Collect During Trial（试用中收集什么）

不要只记录“成功 / 失败”。试用证据应能支持后续修订。

| 证据 | 例子 |
| --- | --- |
| 时间 | setup 用时、学生动手用时、调试用时、总结用时 |
| 导航卡点 | 找不到入口、文件名不清楚、Lesson 顺序不清楚 |
| 概念卡点 | 学生不理解 Input / Transform / Output、状态、消息、阈值 |
| 硬件卡点 | 接线、USB、Board / Port、Serial Monitor、传感器读数异常 |
| 教师兜底点 | 哪一步必须由教师解释、预搭建或直接修复 |
| 安全 / 隐私风险 | 电源、电平、强光、未成年人信息、网络信息 |

公开反馈只提交脱敏后的成人汇总，不提交学生姓名、照片、视频、学校、班级、联系方式、真实网络信息、账号、token 或内部路径。

## How to Send Feedback After Trial（试用后如何反馈）

试用后按 `FEEDBACK.md` 模板提交反馈。建议至少包含：

- 试用模式和范围。
- 学生年龄段与基础。
- 硬件和软件环境。
- 实际完成状态。
- 主要卡点和证据。
- 建议优先修订点。

如果反馈来自真实课堂，先由成人整理和脱敏。公开 issue 中优先使用年龄段，例如 `12-14`、`15-18`，不要写具体身份。

## Stop Conditions（停止条件）

出现以下情况时，不继续扩大试用范围：

- 目标 Lesson 无法在教师预检查后启动。
- 学生需要随机改电源、随机改接线或排查复杂无线 / 网络问题。
- 出现 5V 信号直接进入 ESP32 GPIO、大电流负载、外部电源不明或强光照人眼风险。
- 公开反馈可能包含未成年人可识别信息。
- 试用范围需要修改 Frozen Decisions、默认硬件路线、许可证、公开范围或反馈渠道。

这些情况应先作为 Blocker / Major 反馈记录，再由 Maintainer 组织 review-revise。

## Pilot Use Completion Criteria（完成一次试用的判定）

一次有效 Pilot use 不要求课堂完美跑通。满足以下条件即可进入复盘：

- 试用范围明确。
- 试用前检查有记录。
- 真实使用或备课走查产生了具体证据。
- 反馈已脱敏并按模板整理。
- Maintainer 能判断下一步是修文档、修 Lesson、补 teacher artifact，还是保持现状。

Pilot use 的目标是形成可复盘证据，而不是证明课程已经稳定。
