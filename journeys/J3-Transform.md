# J3 Transform（信息转换）

## Positioning（定位）

J3 是 Foundation 卷的第三段课程旅程（Journey）。它回答一个核心工程问题：同一个输入为什么会产生不同反应。

学生在 J1 见过输出（Output），在 J2 见过输入（Input）。J3 不急着增加更多器材，而是把注意力放到中间的转换（Transform）：系统读到输入后，程序怎样根据规则、阈值、映射或状态决定输出。

## Core Engineering Question（核心工程问题）

同一个输入为什么会产生不同反应。

这个问题在 J3 中被拆成几个更具体的问题：

- 系统读到一个输入后，程序怎样决定要不要输出。
- 改变条件规则，输出行为会怎样变化。
- 改变阈值或映射，触发时机和输出强弱会怎样变化。
- 系统怎样用状态记住过去发生过什么。

## Main Model（主模型）

```text
Input Value → Rule / State / Mapping → Output Behavior
```

这个模型是完整第一性模型中的中间切片：

```text
Input → Transform → Output
```

J3 的重点不是让学生背诵 Transform，而是让学生看见：输出不是只由输入决定，也由中间规则决定。改变规则，系统反应就会改变。

## Learning Goals（学习目标）

完成 J3 后，学生应能：

1. 指出一个小系统中的输入、转换规则和输出。
2. 解释 `if this, then that` 这类规则怎样改变输出行为。
3. 在修改条件、阈值、映射或状态前做出预测。
4. 用图或表表达 `Input → Transform → Output`。
5. 面对系统反应不符合预期时，沿输入、规则和输出分段检查。

## Learning Boundaries（学习边界）

J3 可以使用按钮、LED、光线传感器、蜂鸣器或舵机，但每个 Mission 应只保留一个主要转换关系。若后续确实需要电位器，应先更新 `docs/03-Hardware-Kit.md` 并经过 Hardware Review。

J3 不把条件判断、变量或函数当成语法目录。它们只在服务系统行为解释时出现。

J3 不讲复杂算法、完整数据结构、控制理论或形式化状态机。状态图可以非常简单，只要能表达“过去发生过什么会影响下一次反应”。

## Hardware Boundaries（硬件边界）

J3 继续优先使用 `docs/03-Hardware-Kit.md` 中的 Foundation 推荐套件。当前验证入口使用：

1. ESP32 DevKit 或课堂统一 ESP32 开发板、USB 数据线和基础供电。
2. Breadboard、跳线、按钮或开关、LED 和 220Ω / 330Ω 电阻。

这些硬件服务一个工程关系：输入状态经过程序规则后改变输出行为。

J3 不因为 Journey 递进而自动启用无线、网页或 Raspberry Pi。ESP32 在 J3 仍作为普通微控制器使用；无线通信属于 J4，通用计算设备属于 J5 或后续迁移扩展。

## Candidate Missions（候选任务）

| Mission | 阶段角色 | 核心问题 | 可用硬件 | 关键模型产物 |
| --- | --- | --- | --- | --- |
| J3-M1 If This Then That | Stage 2 代表性 Mission | 条件规则怎样改变系统反应 | ESP32, Button, LED | 条件规则图 |
| J3-M2 Threshold Decision | 后续扩展示例 | 数值超过阈值时系统怎样反应 | ESP32, Light Sensor, LED/Buzzer | 阈值线和触发区间 |
| J3-M3 Mapping | 后续扩展示例 | 输入范围怎样映射到输出强弱 | Light Sensor, LED/Servo | 输入输出映射表 |
| J3-M4 State Machine | 后续扩展示例 | 系统怎样记住过去状态 | Button, LED | 状态转换图 |
| J3-M5 Noise and Stability | 后续扩展示例 | 输入不稳定时系统怎样做出稳定判断 | Light Sensor, LED/Serial | 稳定判断图 |
| J3-EX-M1 Joystick Universe | J3 后探索支线 | 二维输入怎样映射成方向标签或反馈 | ESP32, Joystick, Serial/LED | 方向映射表 |
| J3-EX-M2 Password Gate | J3 后探索支线 | 输入序列怎样通过状态规则触发反馈 | ESP32, Keypad, LED/Buzzer | 密码状态图 |

v0.5 完成 J3 的 Mission 概览，不批量扩写完整 Lesson。`J3-M1 If This Then That` 仍是已有样例入口，其余 Mission 先作为后续扩展方向。

`J3-EX-*` 是完成 J3 规则 / 映射模型后的探索支线。它们可以桥接 J2 输入读数，但默认归属 J3，因为核心挑战是把输入解释成方向、状态或正确 / 错误反馈。

## Mission Design Principles（任务设计原则）

J3 的 Mission 应遵守以下原则：

- 每个 Mission 只围绕一种主要转换关系展开。
- 每次实验只改变一个规则、阈值、映射或状态。
- 预测必须发生在修改规则之前。
- 模型产物应表达输入、规则和输出三段关系。
- 调试应回到模型，先确认输入是否被读到，再确认规则是否符合预期，最后确认输出是否正常。

## Key Model Artifacts（关键模型产物）

| 模型产物 | 用途 | 适合出现的位置 |
| --- | --- | --- |
| 条件规则图 | 表达如果输入为某状态，输出应如何反应 | If This Then That |
| 输入输出表 | 对比不同输入与输出结果 | 任一 Mission |
| 阈值线和触发区间 | 表达什么时候触发输出 | Threshold Decision |
| 输入输出映射表 | 表达输入范围和输出强弱关系 | Mapping |
| 状态转换图 | 表达系统如何记住过去状态 | State Machine |

## Assessment Signals（评估信号）

可观察信号包括：

- 能说出“系统读到了什么、程序怎样决定、输出改变了什么”。
- 能在修改条件规则前预测 LED 或其他输出会怎样。
- 能用图或表表达 `Input → Rule → Output`。
- 能解释同一个按钮输入为什么会因为规则不同而产生不同输出。
- 当系统反应不对时，不只说“坏了”，而是尝试判断问题在输入、规则还是输出。

## What Not To Teach（不教学内容）

J3 暂不讲：

- 完整算法课程。
- 完整 Arduino API。
- 复杂数据结构。
- 形式化状态机理论。
- 控制理论。
- ESP32 无线通信、网页或 Raspberry Pi。

这些内容后续会出现，但不应抢占 J3 的主线。J3 的成功标准是学生能把输入、规则和输出连成一个可解释的小系统。
