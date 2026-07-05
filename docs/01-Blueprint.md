# Blueprint

## Positioning

Blueprint 回答 What：课程由哪些学习旅程构成，每段旅程面向什么工程问题，Mission 如何组织，硬件怎样映射，学习结果如何观察。

Blueprint 不是最终课表，也不是逐课教材。它是一份可扩展的课程架构基线，供后续课程设计、写作和评审继续细化 Journey、Mission 和 Lesson。后续扩展应细化，不应改写顶层理念。

本文记录 Foundation 的结构意图，不承担当前完成度统计。当前完成状态、Human 授权范围和 Pilot readiness gate 以 `COURSE_STATUS.md`、`DOCUMENTATION_MAP.md` 和 gate package 为准。

Foundation 卷的主要任务是建立工程世界观。学生需要理解一个系统如何从真实世界获得信息，如何把信息转成规则、状态或决策，如何产生输出，如何通过反馈改进。硬件路线按能力层递进：`基本元件 → 微控制器 → 通用计算设备`，但课程组织仍按工程模型推进。

## Course Shape

```text
Volume
  ↓
Journey
  ↓
Mission
  ↓
Lesson
```

Volume 是长期路线中的一卷，例如 Foundation、Embedded Systems、Intelligent Systems。

Journey 是一段围绕核心工程问题展开的学习旅程。Foundation 包含五个 Journey：影响世界、感知世界、信息转换、系统连接、系统集成。

Mission 是一个可被几节课承载的任务单元。它通常围绕一个具体情境，例如“让系统根据光线自动反应”或“让两个设备交换状态”。

Lesson 是一节课的具体展开。Lesson 应回答如何引导学生观察、提问、预测、实验、建模和应用。

## Foundation Journey Map

| Journey | 名称 | 核心问题 | 主模型 | 典型输出 |
| --- | --- | --- | --- | --- |
| J1 | 影响世界 | 计算机怎样让真实世界发生变化 | Output | 可控的灯、声音、运动或显示 |
| J2 | 感知世界 | 计算机怎样知道外面发生了什么 | Input | 按钮、传感器、外部信号 |
| J3 | 信息转换 | 同一个输入为什么会产生不同反应 | Transform | 条件、阈值、映射、状态 |
| J4 | 系统连接 | 两个系统怎样交换信息 | Communication | 串口、无线消息、简单协议 |
| J5 | 系统集成 | 怎样把感知、处理和行动组合成系统 | System | 小型自适应或规则驱动系统 |

这五个 Journey 按工程模型展开。它们不是硬件章节，也不是知识点目录。每个 Journey 都要让学生更深入地理解 `Real World → Information → Input → Transform → Output → Feedback → Real World` 的一部分。

硬件能力在 Journey 中逐步出现。早期使用基本元件和微控制器让输入输出关系可见；中期在同一微控制器平台上解锁设备消息和通信；后期使用通用计算设备组织视觉、界面、文件、服务和系统反馈。默认实现上，ESP32 承担 Foundation 的微控制器角色，课堂 PC 承担默认通用计算设备角色，Raspberry Pi 作为独立设备或嵌入式 Linux 的迁移扩展。

## J1 影响世界

### Core Question

计算机怎样让真实世界发生变化。

J1 从 Output 开始，因为输出最容易被学生直接观察。灯亮、声音响、电机转动、屏幕显示，这些反馈能让学生立刻感到程序和真实世界发生了联系。

这一阶段不应急着讲输入。学生先建立一个直觉：程序可以控制外部世界，代码中的规则会变成物理现象。只要这个直觉稳固，后续再加入输入时，系统闭环会更容易理解。

### Engineering Model

```text
Program Rule → Output Device → Real World Change
```

学生应理解输出不是“魔法”。程序通过某种连接控制设备，设备把电信号、数字信号或系统指令变成现实变化。LED 是光，蜂鸣器是声音，舵机是运动，屏幕是可见信息。

早期模型可以很简单：程序给出一个输出状态，设备表现出对应结果。后续可以逐渐加入强弱、快慢、节奏、模式等维度。

### Mission Architecture Map

| Mission | 核心体验 | 可用硬件 | 模型产物 |
| --- | --- | --- | --- |
| Light as Output | 用程序控制一盏灯 | 基本元件、ESP32、LED | 输出链路图 |
| Sound as Output | 用蜂鸣器表达状态 | ESP32、蜂鸣器 | 状态到声音映射表 |
| Motion as Output | 让舵机产生可观察动作 | ESP32、舵机 | 指令到运动关系图 |
| Display as Output | 用串口或屏幕显示信息 | ESP32、Serial Monitor | 信息呈现路径 |

Mission 不应堆叠元件。第一阶段的重点是让学生多次看到“程序规则变成真实变化”，而不是尽快学会更多外设。

### Boundaries

J1 暂不讲复杂电路理论，不讲 PWM 的底层细节，不讲寄存器，不讲电机驱动原理。可以让学生体验亮度、频率和角度变化，但解释只需服务于当前模型。

### Assessment Signals

学生能够指出系统的输出设备，能解释程序中的某个变化会导致哪种现实变化，能在修改输出参数前预测结果，能把“输出”迁移到灯、声音、运动或显示等不同形式。

## J2 感知世界

### Core Question

计算机怎样知道外面发生了什么。

J2 引入 Input。学生已经知道程序可以影响世界，现在需要理解真实世界也可以反过来影响程序。按钮、开关、光线、温度、距离、声音或消息都可以成为输入。

这一阶段的关键不是认识更多传感器，而是理解输入是世界进入系统的方式。传感器不是神秘模块，而是把某种现实变化转换成系统可以读取的信息。

### Engineering Model

```text
Real World Change → Input Device → System Value
```

学生应看到现实变化和系统数值之间的关系。按钮按下可能变成 `1`，松开可能变成 `0`；光线变暗可能让数值变化；距离变近可能让测量结果变小。

这个模型可以自然引出 Information 和 Abstraction。真实世界中发生的是动作、光线、温度或距离；系统读取到的是状态、数字或消息。把现实变化变成系统值，就是输入的核心。

### Mission Architecture Map

| Mission | 核心体验 | 可用硬件 | 模型产物 |
| --- | --- | --- | --- |
| Button as Input | 按钮改变系统状态 | 基本元件、ESP32、Button | 输入状态表 |
| Light as Information | 光线变化变成数值 | ESP32、Light Sensor | 现实变化到数值映射 |
| Distance as Information | 距离被系统读取 | ESP32、Ultrasonic Sensor | 测量关系图 |
| Human Action as Signal | 人的动作触发系统反应 | Button, Potentiometer | 输入事件图 |

Mission 应鼓励学生用串口或显示方式观察输入值。看见数值变化，是从现象进入模型的重要一步。

### Boundaries

J2 不系统讲传感器内部原理，不展开模拟电路，不要求学生掌握 ADC 的完整机制。可以解释“系统读取到一个值”，但不必深入芯片如何完成转换。

### Assessment Signals

学生能够说出输入来自哪里，能区分现实变化和系统读取值，能预测某种现实变化会如何影响输入，能发现传感器值可能不稳定，并开始思考如何处理这种不稳定。

## J3 信息转换

### Core Question

同一个输入为什么会产生不同反应。

J3 是 Foundation 的中枢。学生在 J1 见过输出，在 J2 见过输入，现在需要理解 Transform：系统并不是机械地把输入转成输出，而是根据规则、阈值、状态和上下文决定如何反应。

这一阶段可以把编程基础自然接入工程系统。条件判断、变量、函数、映射、计时和状态机不再是语法练习，而是系统处理信息的方式。

### Engineering Model

```text
Input Value → Rule / State / Mapping → Output Behavior
```

Transform 可以从最简单的条件开始：如果按钮按下，灯亮。再逐渐变成阈值：如果光线低于某个值，灯亮。之后加入映射：光线越暗，灯越亮。最后加入状态：按一次切换开关状态，而不是一直按住。

学生应理解，系统行为由转换规则决定。改变规则，输出就会改变；改变阈值，触发时机就会改变；加入状态，系统就能记住过去发生过什么。

### Mission Architecture Map

| Mission | 核心体验 | 可用硬件 | 模型产物 |
| --- | --- | --- | --- |
| If This Then That | 输入触发输出 | ESP32, Button, LED | 条件规则图 |
| Threshold Decision | 数值超过阈值触发反应 | Light Sensor, Buzzer | 阈值线和触发区间 |
| Mapping | 输入范围映射到输出强度 | Potentiometer, LED/Servo | 输入输出曲线 |
| State Machine | 系统记住过去状态 | Button, LED | 状态转换图 |
| Noise and Stability | 处理不稳定输入 | Sensor, Serial Monitor | 原始值与处理值对比 |

这一 Journey 适合反复使用 Predict。学生在改阈值、改规则、改状态前先预测，再通过实验验证。

### Boundaries

J3 不需要引入复杂算法，不讲完整数据结构，不讲控制理论。状态机可以用非常简单的图表达，不需要形式化定义。

### Assessment Signals

学生能够解释输入如何经过规则变成输出，能在修改规则前预测行为变化，能画出简单状态图，能把同一转换思想迁移到不同输入和输出组合。

## J4 系统连接

### Core Question

两个系统怎样交换信息。

J4 引入 Communication。学生从单设备系统进入多设备或多模块系统。系统连接的核心不是记住协议名，而是理解信息需要被表达、发送、接收和解释。

这一阶段可以从串口消息开始，再过渡到 ESP32 的无线通信。无论使用串口、Wi-Fi、HTTP 还是 MQTT，都应先让学生理解“双方需要约定”。

### Engineering Model

```text
System A Output → Message → System B Input → System B Transform
```

通信把一个系统的输出变成另一个系统的输入。这个观点能把 Communication 放回第一性模型中，而不是把它变成独立技术章节。

消息需要格式。`ON`、`OFF`、`TEMP:26`、`LIGHT:430` 都是简单约定。学生不必一开始理解协议栈，但应知道如果双方对消息的解释不同，系统就会出错。

### Mission Architecture Map

| Mission | 核心体验 | 可用硬件 | 模型产物 |
| --- | --- | --- | --- |
| Serial Message | 用文本消息表达状态 | ESP32, Serial Monitor | 消息格式表 |
| Device to Device | 一个设备通知另一个设备 | ESP32 | 双系统信息流图 |
| Wireless Signal | 无线连接传递输入状态 | ESP32 | 发送端和接收端模型 |
| Simple Remote Control | 远程输入影响本地输出 | ESP32, Web/Button | 端到端链路图 |
| Message Error | 错误消息导致误解 | Serial/Wi-Fi | 错误定位图 |

J4 中可以自然引入调试。通信失败时，问题可能出在发送端、消息格式、连接、接收端或解释规则。学生可以沿模型逐段检查。

### Boundaries

J4 暂不系统讲 TCP/IP、HTTP 细节、加密、安全认证或复杂网络配置。ESP32 的使用应服务于“系统之间交换信息”，而不是变成 Wi-Fi API 教程。

### Assessment Signals

学生能够说出通信双方是谁，消息是什么，谁发送、谁接收、谁解释，能画出信息从一个系统到另一个系统的路径，能根据错误表现判断可能是哪一段出了问题。

## J5 系统集成

### Core Question

怎样把感知、处理和行动组合成一个系统。

J5 把 Foundation 的核心模型组合起来。学生需要完成一个包含输入、转换、输出和反馈的小型系统。这个系统可以被称为“智能”，但这里的智能首先指它能根据环境和规则表现出合适行为，不要求使用机器学习。

系统集成的难点不在于加入更多元件，而在于管理关系。输入可能不稳定，转换规则可能相互影响，输出可能改变下一轮输入，通信可能失败。学生需要用模型组织这些复杂性。

### Engineering Model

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

这个模型在 J5 中完整出现。学生不仅要让系统工作，还要解释系统如何工作，以及如何在系统不工作时定位问题。这里的“环境光”“门的状态”等都是 Real World 中的具体环境条件，不另立 `Environment` 作为第二套顶层模型。

通用计算设备可以在这一阶段作为系统组织平台出现。课堂 PC 可以让学生看到文件、摄像头、界面、进程、本地服务和微控制器如何组合；Raspberry Pi 可以作为后续迁移扩展，用来展示同一系统如何运行在独立小型计算设备上。这里不应把 PC 或 Raspberry Pi 讲成操作系统课程，它们只是展示完整系统组织的载体。

### Mission Architecture Map

| Mission | 核心体验 | 可用硬件 | 模型产物 |
| --- | --- | --- | --- |
| Smart Light | 根据环境光自动调整输出 | ESP32 | 闭环系统图 |
| Simple Alarm | 感知异常并发出反馈 | Sensor, Buzzer, LED | 触发规则和状态图 |
| Connected Monitor | 采集信息并远程显示 | ESP32, Serial/PC | 信息链路图 |
| System Dashboard | 在串口、屏幕或网页展示系统状态 | ESP32, PC | 输入到显示模型 |
| Final Foundation Project | 组合输入、转换、输出和反馈 | ESP32, PC；Raspberry Pi 可扩展 | 完整系统说明 |

Final Project 应定义为：能感知环境、根据规则处理信息、并产生物理或可见反馈的小型系统。这个定义足以承接 Intelligent Systems 的长期方向，又不会过早要求 AI。

### Boundaries

J5 不要求复杂 UI，不要求云服务，不要求机器学习模型，不要求生产级稳定性。系统可以小，但关系必须清楚。

### Assessment Signals

学生能够独立画出完整系统图，解释输入、转换、输出和反馈，能在系统失效时提出分段检查方法，能说明自己的设计取舍，能把一个已有系统改造成新的行为。

## Hardware Mapping

| 能力层 | Foundation 中的角色 | 默认实现 | 不承担的任务 |
| --- | --- | --- | --- |
| 基本元件 | 让连接、路径、方向、输入和输出现象可见 | 面包板、跳线、LED、电阻、按钮、传感器、执行器 | 不讲完整电子学 |
| 微控制器 | 建立程序和真实世界之间的输入、输出、转换和通信关系 | ESP32；Arduino / Pico 作为备用或迁移路径 | 不讲完整 MCU 架构或板卡 API |
| 通用计算设备 | 组织视觉、界面、文件、进程、本地服务和系统反馈 | 课堂 PC；Raspberry Pi 作为扩展迁移平台 | 不讲操作系统课程或单板机运维 |

硬件映射不是按品牌分段。ESP32 在 J1–J3 只作为普通微控制器使用，主要承担 GPIO、输入输出和串口观察；到 J4 再使用同一平台的通信能力。课堂 PC 默认承担通用计算设备角色，Raspberry Pi 只在需要把 PC 上已理解的系统迁移到独立小型计算设备时进入。

如果某个 Lesson 使用了更复杂硬件，却没有引入新的工程关系，就应考虑换回更简单工具。工具选择应遵循 Less, but Better。

## Hardware Progression Policy

硬件路线和 Journey 路线是两条不同的递进线。

Journey 按工程模型递进：Output → Input → Transform → Communication → System。硬件按能力层递进：基本元件 → 微控制器 → 通用计算设备。二者不应被强行一一绑定。

Foundation 的硬件进入遵循“最低可用复杂度”原则：只要更简单的器材足以暴露当前工程关系，就不引入更复杂的硬件。更复杂硬件只有在带来新的工程关系时才进入课程。

### 硬件进入规则

| 硬件层级 | 进入条件 | 服务的工程关系 | 不应承担的任务 |
| --- | --- | --- | --- |
| 基本元件 | 需要看见连接、路径、方向、开关和可见输出 | 真实连接如何影响输出或输入 | 不讲完整电学理论 |
| 微控制器 | 需要让程序读取输入、控制输出、记录状态或交换消息 | 程序和真实世界之间的输入、输出、转换和通信 | 不讲完整 MCU 或板卡 API |
| 通用计算设备 | 需要摄像头、文件、界面、本地服务或更复杂的信息处理 | 完整系统如何组织输入、处理、输出和反馈 | 不讲操作系统、Linux 或 PC 运维 |

### Journey 与硬件的关系

J1 可以从基本元件开始，让学生先看见输出和连接路径；但 J1 的核心问题是“计算机怎样让真实世界发生变化”，因此代表性 Mission 应过渡到 ESP32 微控制器，让程序规则和输出设备建立关系。

无程序电路可以作为 J1 早期的前置活动，帮助学生观察输出路径、元件方向和连接关系；但它不能替代 J1 的代表性 Mission。代表性 Mission 需要让学生看到程序规则如何控制输出设备。

J2 和 J3 继续使用 ESP32 的微控制器能力，不因为 Journey 递进而启用无线、网页或复杂外设。输入和转换的主要难点不是硬件复杂度，而是学生能否区分现实变化、系统读数、规则和输出行为。

J4 才自然使用 ESP32 的通信能力，因为它的核心问题是系统之间怎样交换信息。J5 可以根据系统集成需要引入课堂 PC 作为通用计算设备；Raspberry Pi 只在“从 PC 迁移到独立小型计算设备”这个关系需要出现时使用。

Raspberry Pi 不进入 Foundation 默认样例链路。它只应作为后续扩展或迁移平台，在独立运行、嵌入式 Linux 或部署迁移这些关系需要出现时使用。

### Mission 与 Lesson 约束

每个 Mission 或 Lesson 都应说明当前使用的最小硬件集合，以及为什么这些硬件足以暴露本次工程关系。

一个 Lesson 不应同时引入多个新硬件层级。例如，不应在同一节课中首次引入面包板接线、微控制器上传、无线通信和新的传感器。硬件递进可以在同一个 Journey 内通过多个 Mission 或 Lesson 逐步发生，也可以在不同 Journey 中自然发生；但每次递进都必须服务当前模型。

硬件递进优先通过前置活动、Mission 内多个 Lesson 或后续 Mission 逐步发生。拆分后的每一步都应有清楚的观察对象和模型产物。

如果 Author 为了让项目更丰富而加入蜂鸣器、舵机、屏幕、无线通信、PC 视觉或 Raspberry Pi，却没有带来新的输入、转换、输出、通信或系统关系，Reviewer 应要求退回更简单硬件。

## Mission Template

```text
Question → Predict → Observe → Experiment → Model → Challenge → Summary
```

Question 定义本 Mission 的核心问题。问题应来自真实世界或可观察系统，而不是来自技术目录。

Predict 要求学生在动手前先说出预期结果。预测可以是口头表达、图示、表格或简单文字。预测错误也有价值，因为它暴露了学生当前模型。

Observe 让学生看见现象或系统状态。观察可以发生在实验前，也可以贯穿实验过程。串口输出、LED 状态、传感器数值、网络消息和屏幕反馈都可以成为观察对象。

Experiment 改变系统中的一个关键变量并记录结果。实验应避免同时引入太多变化，否则学生无法建立清晰因果关系。

Model 把实验结果组织成可表达的关系。模型产物可以是系统图、输入输出表、状态图、消息格式表、故障定位图或解释性段落。

Challenge 让学生迁移模型。挑战不应只是“做一个更复杂版本”，而应让学生把同一模型用于新的输入、新的输出、新的规则或新的连接方式。

Summary 帮助学生用自己的话描述学到的系统关系。总结应聚焦模型，而不是步骤。

## Lesson Writing Guidance

Lesson 作者应先明确本节课唯一的核心变量。一个 Lesson 可以引入新输出、新输入、新转换规则、新通信关系或新调试方法，但不宜同时引入多个核心变量。

每节课应包含一个明确的模型产物。没有模型产物的项目容易退化成照步骤制作。模型产物不需要漂亮，但必须能表达系统关系。

Lesson 应保留真实故障。示例中可以安排“灯不亮时怎么检查”“传感器值跳动说明什么”“消息格式错了会怎样”。这些内容比纯成功路径更能培养工程思维。

Lesson 面向学生的语言应具体。文档内部可以使用 Information、Abstraction、Model，但课堂表达应尽量落到“发生了什么”“系统读到了什么”“程序怎样决定”“输出改变了什么”。

## Assessment Framework

Assessment 重点评价学生是否建立模型，而不是是否记住知识点。

| 能力 | 可观察表现 | 适合证据 |
| --- | --- | --- |
| Explain | 能解释系统如何工作 | 口头说明、系统图 |
| Predict | 能在实验前预测变化 | 预测记录、输入输出表 |
| Model | 能表达系统关系 | ITO 图、状态图、消息表 |
| Debug | 能分段定位问题 | 故障定位图、检查记录 |
| Transfer | 能迁移到新场景 | 改造项目、替换输入输出 |
| Reflect | 能说明设计取舍 | 简短说明、对比图 |

评估不应变成考试题。更适合的方式是观察学生在项目中的解释、预测和调试过程。一个学生如果能清楚说明“问题可能出在输入，因为串口没有读到变化”，这比背出传感器型号更有价值。

### Foundation Completion Signals

完成 Foundation 后，学生应能：

1. 用 `Input → Transform → Output` 解释一个小系统。
2. 区分真实世界信息和系统读取到的输入值。
3. 根据输入变化预测输出变化。
4. 画出简单系统图、状态图或消息流图。
5. 沿输入、转换、输出和连接关系定位故障。
6. 把同一模型迁移到新的元件、设备或项目。

这些表现共同说明学生建立了工程世界观。它们不要求学生成为硬件专家，也不要求学生掌握某种语言的全部语法。

## Knowledge Graph Timing

```text
Electricity → GPIO → Sensor → MCU → Communication → General Computing → Intelligent System
```

这条知识链应服务课程节奏，而不是变成章节目录。

| Concept | 第一次出现 | 深化时机 | 表达方式 |
| --- | --- | --- | --- |
| Electricity | J1 | J2 调试连接时 | 路径、方向、连接 |
| GPIO | J1 | J2/J3 输入输出闭环 | 引脚读写 |
| Sensor | J2 | J3 处理不稳定输入 | 现实变化到系统值 |
| MCU / 微控制器 | J1 | J3 小型控制系统，J4 设备协作 | 程序通过 GPIO 读输入、控输出 |
| Communication | J4 | J5 多系统集成 | 消息和约定 |
| General Computing / 通用计算设备 | J5 | 后续迁移扩展 | 文件、界面、摄像头、服务 |
| Intelligent System | J5 | Intelligent Systems 卷 | 感知、规则、反馈 |

同一概念可以多次出现，但每次只增加必要解释。这样既保护 Less, but Better，也能形成 Spiral Learning。

## Micro Knowledge Policy

Foundation 允许分散加入少量基础知识，但它们必须作为微知识（Micro Knowledge）出现。微知识不是完整学科讲解，而是帮助学生理解当前系统正在发生什么的短小背景说明。

微知识不能成为 Journey 或 Mission 的核心问题。Journey 和 Mission 仍然围绕工程模型组织，微知识只作为理解当前模型的支架。

微知识应遵守四个条件：

- 按需出现：只在当前 Mission 或 Lesson 真正使用到时出现。
- 短小解释：通常 3–6 句话、一张简图、一张小表或一个类比即可。
- 服务模型：解释后应帮助学生理解 Input、Transform、Output、Communication 或 System 的某一段关系。
- 不做考点：微知识是理解支架，不应变成背诵定义或脱离项目的练习。

### 微知识范围

| 范围 | 典型内容 | 首次适合出现 | 解释边界 |
| --- | --- | --- | --- |
| 简单电路 | 电源、路径、方向、接地、电阻、LED、开关、二极管 | J1 | 只解释到能观察输出和定位连接问题；二极管只在解释 LED 方向时轻触，不作为独立器件展开 |
| 电路图与接线图 | 简化电路图、接线示意、符号和真实元件的对应 | J1 | 只画当前实验需要的最小关系 |
| 常见输出元件 | LED、蜂鸣器、舵机、屏幕或串口显示 | J1 | 说明它如何把系统输出变成可见、可听或可运动变化 |
| 常见输入元件 | 按钮、电位器、光线、温度、距离等传感器 | J2 | 说明它如何把现实变化变成系统值 |
| 控制器 | Arduino、MCU、GPIO、引脚 | J1–J3 | 说明它如何读输入、按规则控制输出 |
| 程序与状态 | 变量、计时、状态、内存的临时记录作用 | J3 | 说明系统如何记住和改变行为 |
| 通信与网络 | 消息、格式、发送、接收、地址、连接 | J4 | 说明系统之间如何约定并交换信息 |
| 操作系统 | 文件、进程、设备、摄像头、服务 | J5 | 说明完整计算机如何组织多个能力 |
| 智能系统 | 规则、反馈、数据、模型 | J5 与后续卷 | 不提前展开机器学习训练流程 |

### 图示规则

电路图、接线图、系统图和消息图都可以作为微知识载体，但图必须服务当前模型。

J1 早期可以使用最小电路图，例如：

```text
ESP32 GPIO → Resistor → LED → GND
```

这类图只用于表达连接路径和输出关系，不要求学生掌握完整电路图符号体系。随着 Journey 推进，图示可以逐步从接线图过渡到系统图、状态图和消息流图。

如果一个微知识无法回答“它在当前系统中起什么作用”，就不应放进正文。

## Scope Boundaries

Foundation 不展开完整电子学。电阻、电压、电流、电路连接只解释到能支持观察和调试。

Foundation 不变成板卡 API 教程。函数只在服务输入、转换和输出模型时出现。

Foundation 不变成通信协议课。串口、Wi-Fi、HTTP 或其他消息机制只服务“系统之间交换信息”的理解。

Foundation 不变成操作系统课程。PC 或 Raspberry Pi 的出现是为了展示完整系统，而不是教授命令大全。

Foundation 不把智能系统等同于机器学习。规则、状态、反馈和简单决策已经足以构成早期智能系统体验。

## Future Extension Rules

Foundation 的 Journey、Mission 和授权范围内 Lesson 已基本成型。后续扩展不再以“先补代表性样例”为默认目标，而应先判断新增内容服务哪类缺口：

1. Pilot use 需要的教师材料、试用范围、反馈记录和 release identity。
2. 已有 Lesson 的 teachability、硬件准备、安全边界或时间控制修订。
3. Post-pilot 根据真实反馈产生的缺口修正。
4. 后续卷或扩展平台的迁移设计，例如 Embedded Systems 或 Intelligent Systems。
5. Assessment 样例，展示如何从学生解释、预测、证据记录和调试中判断模型是否建立。

新增内容应扩充解释、样例、教师材料或评估证据，不应新增顶层理念。每次扩展都应回到 `PROJECT_CONTEXT.md` 的 Frozen Decisions，并确认没有把硬件清单、平台选择或某个工具升级成课程主线。

## Baseline Summary

Foundation 的课程架构以工程模型为主轴，以硬件为载体，以 Mission 为学习单元，以模型产物作为学习证据。

五个 Journey 从 Output、Input、Transform 到 Communication 和 System，逐步把学生带向完整系统理解。每个阶段都应让学生看见真实世界和计算机系统之间的关系，而不是只学会使用某个工具。

Architecture Baseline 的目标是让后续扩展有稳定边界。只要后续文档持续遵守 Question Driven、Learning by Building、Less, but Better 和 Never Explain Everything，这套课程就可以在不丢失初心的情况下逐步长成完整教材。
