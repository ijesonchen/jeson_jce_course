# J1-M4 Display as Output（显示作为输出）

## Mission Identity（任务身份）

`J1-M4 Display as Output` 是 J1 的后续 Mission brief。它让学生看到：输出也可以是一条可读信息。

本 Mission 优先使用 Serial Monitor 作为最小显示窗口。它不是通信课，也不是串口 API 教程；它只帮助学生理解程序怎样把状态变成可见文字。

## Mission Role in Journey（任务在 Journey 中的作用）

J1-M4 承接光、声音和运动 Mission，把输出形式迁移到“可读信息”。它不把 Serial Monitor 讲成通信协议，也不引入外接屏幕或网页；唯一新增的主要工程关系是：程序可以把状态变成文字，让人理解系统正在做什么。

这个 Mission 为后续 J4 的通信和 J5 的系统仪表盘留下入口，但在 J1 中只处理显示作为输出，不讨论消息在设备之间传输或完整 UI 设计。

## Core Question（核心问题）

系统怎样把信息显示出来。

这个问题拆成三层：

- 程序中的状态或规则怎样变成一行文字。
- 不同文字怎样帮助人理解系统正在做什么。
- 看不到文字时，怎样检查程序、连接、窗口和设置。

## Experiment Definition（实验定义）

- 最小成功标准：学生能在 Serial Monitor 或等价串口监视窗口中看到程序打印的固定文字，并能解释这行文字代表的系统状态。
- 默认课堂实现路径：使用 ESP32 DevKit、USB 数据线、课堂电脑和 Arduino IDE Serial Monitor，在教师预配置的固定波特率下运行最小打印示例；可选复用 J1-M1 的 LED 作为物理输出对照。
- 唯一核心变量：显示文字的内容或显示时机。
- 核心现象：程序中的文字或间隔改变后，屏幕上的可见消息随之改变；窗口、端口或速率设置错误时，消息可能缺失或不可读。
- 最终系统关系：学生应能表达 `Program State → Serial Print → Screen Text → Human Understanding`，并用状态到文字表说明不同显示内容的含义。

## HW Kit / Hardware Contract（硬件套件 / 硬件契约）

引用 `docs/03-Hardware-Kit.md` 的采购分组：

- ESP32 微控制器包：ESP32 DevKit 或课堂统一 ESP32 开发板、USB 数据线、课堂电脑与 Arduino IDE 2。
- 基础元件组：可选 LED、限流电阻、跳线，仅用于复用 J1-M1 的物理输出对照。

每组实际使用：

| 器材 / 环境 | 每组数量 | 教师备用 | 本 Mission 角色 |
| --- | --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 1 块 | 每班 1–2 块 | 运行打印规则 |
| USB 数据线 | 1 根 | 每 5 组备用 1–2 根 | 供电、上传程序、连接 Serial Monitor |
| 课堂电脑 | 每组或每两组 1 台 | 教师演示机 1 台 | 打开 Arduino IDE 与 Serial Monitor |
| Arduino IDE Serial Monitor | 1 个观察窗口 | 教师演示窗口 | 显示输出窗口 |
| LED + 电阻 + 跳线 | 可选复用 1 套 | 按 J1-M1 备用 | 对照物理输出与文字输出 |

教师预配置 / 预检查：

- 提前确认开发板、USB 数据线、端口选择和 Serial Monitor 可用。
- 示例工程和 Serial Monitor 使用同一固定波特率，例如 9600。
- 准备一套能稳定打印 `READY`、`RUNNING`、`DONE` 等短文字的示例工程。
- 如果使用 LED 对照，应复用 J1-M1 已验证接线，不新增复杂器材。

学生参与边界：

- 学生主要观察、预测和修改固定代码中的显示文字、显示顺序或间隔。
- 学生不配置复杂串口参数，不处理底层通信协议，不搭建网页或外接屏幕。
- Mission brief 不写完整 IDE 操作步骤；窗口打开、固定波特率、端口选择和缺失信息排查由 Lesson 写清。

当前硬件足够性：

ESP32、USB 数据线和 Serial Monitor 已经足以暴露“程序状态变成可见文字”。本 Mission 不默认引入 LCD / OLED、第二块 ESP32、Raspberry Pi、Web 页面或无线环境，因为它们会把注意力转向屏幕驱动、网络或完整系统。

## System Model（系统模型）

```text
Program Rule → Display Output → Visible Message
```

最小样例可以表达为：

```text
System State → Serial Text → Human Understanding
```

## Learning Boundaries（学习边界）

本 Mission 只处理显示作为输出，不同时推进输入、通信协议、外接屏幕 UI 或网页界面。

本 Mission 不系统讲串口通信、波特率原理、缓冲区、字体、屏幕驱动或完整 ESP32 Serial API。显示只解释到足以支持观察、预测和调试。

本次明确不引入：

- LCD / OLED 外接屏幕
- 传感器
- 第二块 ESP32
- Raspberry Pi
- Web 页面
- 无线通信

## Observable Evidence（可观察证据）

学生和教师应能直接观察或收集以下证据：

- Serial Monitor 是否打开并显示文字。
- 文字内容、出现时机和重复间隔是否符合程序与预测。
- 端口、USB、窗口或速率设置错误时，是否出现缺失信息或乱码等可观察现象。
- 学生完成的信息呈现路径、状态到文字表和缺失信息故障定位图。

## Expected Outcomes（预期产出）

本 Mission 结束时，学生应理解显示也是输出：程序可以把内部状态变成可读文字，让人知道系统正在做什么。学生不需要理解串口通信底层、完整 Serial API、屏幕驱动或 UI 设计。

## Assessment Signals（评估信号）

完成本 Mission 后，学生应能：

- 指出 Serial Monitor 是本系统的显示输出窗口。
- 解释某条打印规则会显示什么信息。
- 在修改文字或间隔前预测显示变化。
- 用图或表表达 `Program State → Screen Text → Human Understanding`。
- 看不到信息时，能分段检查程序、连接和显示窗口。

## Lesson Decomposition（课时拆解）

| Lesson | 唯一核心变量 | 主要模型产物 | 不跨越的边界 |
| --- | --- | --- | --- |
| J1-M4-L1 Print Status to Serial Monitor | 程序规则显示一条固定文字 | 信息呈现路径 | 不讲串口通信底层，不新增外接屏幕或网页 |
| J1-M4-L2 Change the Message Pattern | 只改显示文字字段、显示顺序或间隔中的一个 | 状态到消息表 | 不改变端口、窗口设置或显示设备 |
| J1-M4-L3 Debug Missing Message | 只检查一段信息输出链路的故障证据 | 信息故障定位图 | 不引入通信协议、网络或 UI 设计 |

三节 Lesson 正文位于 `../lessons/`，并沿用本 Mission 的固定显示窗口边界。

拆分边界：

- L1 只确认“程序能显示一条可读信息”，不要求学生理解串口通信细节。
- L2 不新增显示设备，只改变文字内容、状态标签或显示间隔，建立状态到消息表。
- L3 不新增输出形式，专注信息缺失、乱码、端口错误、窗口未打开或程序未运行时的分段排查。

## Learning Flow Skeleton（学习流程骨架）

### Question（问题）

从一个可观察问题开始：如果系统没有灯或声音，我们怎样知道它正在做什么。

学生先看到 Serial Monitor 上出现一行文字，再把文字和程序中的输出规则对应起来。

### Predict（预测）

学生在修改文字前先预测：

- 如果程序打印 `READY`，窗口会显示什么。
- 如果把文字改成 `RUNNING`，人会怎样理解系统状态。
- 如果重复打印太快，观察会不会更清楚。

### Observe（观察）

学生观察可见证据：

- Serial Monitor 是否打开。
- 文字是否出现。
- 文字内容是否和程序一致。
- 文字出现的时机是否符合预期。

### Experiment（实验）

每次只改变一个关键变量：

- 改变显示文字。
- 改变显示时机。
- 改变重复显示的间隔。

不要同时改变端口、开发板、代码逻辑和观察窗口设置。

### Model（建模）

本 Mission 至少产出一张信息呈现路径：

```text
Program State → Serial Print → Screen Text → Human Understanding
```

也可以使用显示记录表：

| 程序状态 | 显示文字 | 人怎样理解 |
| --- | --- | --- |
| 准备好 | `READY` | 系统可以开始 |
| 正在运行 | `RUNNING` | 系统正在执行 |
| 完成 | `DONE` | 任务结束 |

### Challenge（挑战）

挑战应迁移信息表达，而不是增加屏幕或界面复杂度。

可选挑战：

- 为三个系统状态设计清楚的显示文字。
- 比较 `OK` 和 `READY` 哪个更容易理解。
- 说明为什么文字太多或刷新太快反而难观察。

### Summary（总结）

学生应能用自己的话说明：

- Serial Monitor 可以作为显示输出窗口。
- 程序可以把状态变成可见文字。
- 显示文字帮助人理解系统状态。
- 如果看不到文字，可以沿程序、USB、端口、窗口设置逐段检查。

## Key Model Artifacts（关键模型产物）

| 模型产物 | 用途 | 最小形式 |
| --- | --- | --- |
| 信息呈现路径 | 表达状态如何变成文字 | 箭头图 |
| 状态到文字表 | 表达文字和含义 | 三列表格 |
| 缺失信息故障定位图 | 支持排查 | 程序、USB、端口、窗口、文字 |

## Extensions and Non-goals（扩展与非目标）

本 Mission 暂不讲：

- 串口通信底层原理。
- 完整 Serial API。
- LCD / OLED 驱动。
- UI 设计和网页显示。
- ESP32、Raspberry Pi 或网络通信。

这些内容后续可以出现，但本 Mission 只保持一个重点：程序怎样把信息显示给人看。
