# J5-M5-L1 Choose a Small System Problem（选择一个小系统问题）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 怎样把最终项目问题缩小到可观察、可解释 |
| 唯一主要新变量 | 项目问题是否足够小 |
| 主要产出 | 小问题卡、输入 / 输出候选表、删减理由 |

本节不搭建硬件。学生先把想做的作品缩成一个可以用 Foundation 模型解释的小系统问题。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`我想做的项目，能不能缩成一个清楚的小系统？`

```text
Real Situation -> Small Problem -> One Input -> One Rule / State -> One Feedback
```

### Task 1（任务一：写项目问题卡）

| 项目 | 我的填写 |
| --- | --- |
| 我想帮助谁 |  |
| 他们遇到的一个小问题 |  |
| 系统需要感知什么 |  |
| 系统需要给人什么反馈 |  |
| 我能在课堂上观察到什么证据 |  |

### Task 2（任务二：做小问题检查）

| 检查项 | 是 / 否 | 如果不是，怎样缩小 |
| --- | --- | --- |
| 只有 1 种主要输入 |  |  |
| 只有 1 条主要规则 / 状态 |  |  |
| 只有 1 种主要输出 / 反馈 |  |  |
| 不需要新平台或云服务 |  |  |
| 失败时能看到证据 |  |  |

### Task 3（任务三：删掉过大的功能）

| 我想加的功能 | 它会增加什么复杂度 | 我是否先删掉 | 理由 |
| --- | --- | --- | --- |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

示例：

| 原想法 | 缩小后的问题 |
| --- | --- |
| 做一个智能房间系统 | 当门打开时，用 LED / 串口显示 `DOOR_OPEN` |
| 做一个安全机器人 | 当距离太近时，显示 `TOO_CLOSE` 并点亮 LED |
| 做一个完整网页监控 | 在 Serial Monitor 里显示 `input`、`state`、`output` |

## Project Boundaries（项目边界）

本节明确不选择 Raspberry Pi、摄像头、Linux 服务、网页、云服务、数据库、账号系统、AI 或高功率执行器。只要项目需要这些内容，先退回小问题卡，或等待 Human gate 和单独 Hardware Review。

## Assessment Signals（评估信号）

- 学生能把一个大想法缩成一个小问题。
- 学生能说出输入、规则 / 状态和反馈各是什么。
- 学生能主动删掉至少一个会让系统过大的功能。

## What Not To Teach（不教学内容）

本节不讲接线、代码、网页、产品设计、商业计划、Raspberry Pi、Linux、云服务或 AI。
