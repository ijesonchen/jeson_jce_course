# J5 System（系统集成）

## Positioning（定位）

J5 是 Foundation 卷的第五段课程旅程（Journey）。它回答一个核心工程问题：怎样把感知、处理和行动组合成一个系统。

学生在 J1 看见输出（Output），在 J2 看见输入（Input），在 J3 看见转换（Transform），在 J4 会逐步看见系统之间的通信（Communication）。J5 不再把这些关系分开练习，而是让学生把它们组织成一个能够根据环境变化做出反应、产生反馈、并可被解释和调试的小型系统。

J5 中的“系统”不是更大、更炫的作品，而是关系更完整的作品。一个合格的 J5 项目应能说明：信息从哪里来，系统怎样处理，输出怎样影响真实世界，新的结果又怎样成为下一轮反馈。

## Core Engineering Question（核心工程问题）

怎样把感知、处理和行动组合成一个系统。

这个问题在 J5 中被拆成几个更具体的问题：

- 系统从环境中获得了什么信息。
- 输入值经过哪些规则、状态或通信关系被处理。
- 输出设备或显示界面怎样把处理结果反馈给人或环境。
- 输出结果是否会改变下一轮输入。
- 当系统行为不符合预期时，应该沿哪些部分分段检查。

## Main Model（主模型）

```text
Real World
  ↓
Information
  ↓
Input
  ↓
Transform
  ↓
Output
  ↓
Feedback
  ↓
Real World
```

这个模型是 Foundation 第一性模型在一个完整小系统中的呈现：

```text
Real World → Information → Input → Transform → Output → Feedback → Real World
```

J5 的重点不是让学生一次掌握所有平台或所有元件，而是让学生能用模型组织复杂性。系统可以很小，但关系必须清楚。

## Learning Goals（学习目标）

完成 J5 后，学生应能：

1. 用系统图指出一个项目中的输入、转换、输出和反馈。
2. 解释系统怎样根据环境信息和规则产生行动。
3. 在改变阈值、规则、显示方式或反馈方式前做出预测。
4. 说明输出结果怎样影响环境或下一轮输入。
5. 面对系统失效时，沿输入、转换、输出、通信和反馈分段定位问题。
6. 为自己的最终项目说明设计取舍：为什么选择这些输入、输出、规则和硬件。

这些目标不要求学生掌握复杂网络、Linux 系统管理或机器学习。J5 的成功标准是学生能把一个小系统看成可解释、可调试、可改造的工程结构。

## Learning Boundaries（学习边界）

J5 可以使用 ESP32、课堂 PC，并在 Human 明确确认后的扩展中使用 Raspberry Pi，但每个 Mission 都应先选择能表达当前工程关系的最低可用复杂度。

J5 不把“智能系统”等同于机器学习。Foundation 阶段的智能首先表现为：系统能感知环境，按规则或状态处理信息，给出合适反馈，并允许人沿模型改进它。

J5 不追求复杂 UI、云服务、生产级稳定性、完整网络协议、Linux 命令大全或多传感器融合。系统集成的重点是关系清楚，而不是器材数量多。

## Hardware Boundaries（硬件边界）

J5 允许使用的硬件层级：

1. ESP32：用于最小输入、转换、输出、反馈闭环，以及需要时的状态消息。
2. 课堂 PC：J5 需要系统集成时，作为通用计算设备承担串口观察、界面、文件、本地服务或视觉入口。
3. Raspberry Pi：只在 Human 明确确认后的后续扩展中使用，用于把 PC 上已理解的系统迁移到独立小型计算设备。

J5 暂缓使用的硬件层级和能力：

- 不引入云平台、账号系统、数据库或公网部署。
- 不引入需要独立高压供电或复杂电源管理的执行器。
- 不引入机器学习训练设备或复杂 AI 推理环境。
- 不引入多个全新传感器同时作为首次体验。

当前验证入口优先使用 `J5-M1 Smart Light`。它的最小硬件集合是 ESP32 DevKit 或课堂统一 ESP32 开发板、USB 数据线、Breadboard、LED、220Ω / 330Ω 电阻、光线传感器或光敏电阻模块、跳线。这个入口能用最少硬件呈现完整闭环：环境光变化进入系统，规则决定 LED 输出，LED 改变可见环境并形成反馈。

ESP32 在需要状态消息观察或交换状态时进入。Raspberry Pi 不作为 v0.5 默认准备项，只在后续明确需要完整计算机组织时进入。平台升级必须服务新的系统关系，而不是为了升级器材而升级。

## Candidate Missions（候选任务）

| Mission | 阶段角色 | 核心问题 | 平台 / 观察界面 | 关键模型产物 | Brief |
| --- | --- | --- | --- | --- | --- |
| J5-M1 Smart Light | J5 验证入口 | 系统怎样根据环境自动调整输出 | ESP32, Light Sensor, LED | 闭环系统图 | `missions/J5-M1-Smart-Light.md` |
| J5-M2 Simple Alarm | 后续扩展示例 | 系统怎样发现异常并发出反馈 | ESP32, Sensor, Buzzer, LED | 触发规则和状态图 | `missions/J5-M2-Simple-Alarm.md` |
| J5-M3 Connected Monitor | 后续扩展示例 | 系统怎样采集信息并让观察端看见 | ESP32, Sensor, Serial Monitor | 信息链路图 | `missions/J5-M3-Connected-Monitor.md` |
| J5-M4 System Dashboard | 后续扩展示例 | 系统怎样把运行状态组织成可读界面 | ESP32, Serial/Web status | 输入到显示模型 | `missions/J5-M4-System-Dashboard.md` |
| J5-M5 Final Foundation Project | Foundation 收束项目 | 怎样设计一个可解释的小型完整系统 | ESP32 默认；PC 可作为通用计算设备；Raspberry Pi 需人工确认 | 完整系统说明 | `missions/J5-M5-Final-Foundation-Project.md` |
| J5-EX-M1 Magnetic Door Guard | J5 后探索支线 | 门状态怎样进入系统并触发提醒 | ESP32, Magnetic Sensor, LED/Buzzer | 输入到报警链路图 | `missions/J5-EX-M1-Magnetic-Door-Guard.md` |
| J5-EX-M2 Guardian Box | J5 后探索支线 | 多个事件输入怎样组合成守护系统 | ESP32, Event Sensor, LED/Buzzer | 事件触发规则图 | `missions/J5-EX-M2-Guardian-Box.md` |

这些 Mission 的顺序不等于固定课表。早期应优先选择输入稳定、输出可见、反馈直接、调试路径清楚的系统。只有当前一个系统关系已经清楚时，才进入连接、仪表盘或完整计算机组织。

`J5-EX-*` 是完成 J5 系统模型后的探索支线。它们可以复用 J2 的事件输入，但默认归属 J5，因为核心目标是把输入、规则、输出和反馈组合成一个可解释的小系统。

本 Journey 只保留 Mission 概览粒度。每个 Mission 的定位、流程、硬件 brief、关键模型产物和评估信号，放在对应的 `missions/` 独立文件中维护。

## Mission Design Principles（任务设计原则）

J5 的 Mission 应遵守以下原则：

- 每个 Mission 都必须显式包含输入、转换、输出和反馈。
- 每次实验只改变一个主要系统关系。
- 新硬件层级只在旧硬件无法自然呈现新工程关系时进入。
- 模型产物应表达完整链路，而不是只记录器材或步骤。
- 调试应从系统图出发，分段检查输入、规则、输出、通信和反馈。
- 挑战任务应改进模型清晰度或系统可解释性，而不是堆叠功能。

## Key Model Artifacts（关键模型产物）

| 模型产物 | 用途 | 适合出现的位置 |
| --- | --- | --- |
| 闭环系统图 | 表达环境、输入、转换、输出和反馈 | Smart Light |
| 触发规则和状态图 | 表达异常如何触发并保持 | Simple Alarm |
| 信息链路图 | 表达采集端、消息和观察端显示 | Connected Monitor |
| 输入到显示模型 | 表达状态如何被仪表盘呈现 | System Dashboard |
| 完整系统说明 | 表达问题、设计、调试和取舍 | Final Foundation Project |

## Assessment Signals（评估信号）

可观察信号包括：

- 能用系统图说明输入、转换、输出和反馈。
- 能区分环境信息、系统读数和显示给人的状态。
- 能在改变阈值、规则、消息或显示方式前做出预测。
- 能说明输出如何影响环境、人或下一轮输入。
- 能沿系统图定位故障，而不是只说“程序坏了”。
- 能说明为什么选择当前硬件，以及为什么没有加入更复杂硬件。

## What Not To Teach（不教学内容）

J5 暂不讲：

- 机器学习训练流程。
- 复杂 UI 和前端框架。
- 云平台、数据库和账号系统。
- 生产级监控和可靠性工程。
- 完整 TCP/IP、HTTP 或网络安全。
- Linux 命令大全或系统管理。
- 高压电源、大功率执行器或复杂机械结构。

这些内容后续可能出现，但不应抢占 Foundation 的收束目标。J5 的成功标准是学生能把一个小型系统解释清楚、调试清楚，并说明自己的设计取舍。

## Relationship to Adjacent Journeys（与相邻 Journey 的关系）

J5 收束 J1 到 J4。

J1 提供输出直觉，J2 提供输入直觉，J3 提供规则和状态直觉，J4 提供通信和消息直觉。J5 把这些直觉组合成完整系统，让学生看到工程系统不是孤立元件或单段代码，而是一组可以被建模、预测、实验和改进的关系。

完成 J5 后，学生不一定能独立完成复杂工程项目，但应能带着系统模型进入后续 Embedded Systems 和 Intelligent Systems 的学习：先问系统获得了什么信息，怎样处理，产生什么输出，反馈怎样影响下一步。
