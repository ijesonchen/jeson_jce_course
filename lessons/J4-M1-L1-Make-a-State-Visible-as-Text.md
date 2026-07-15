# J4-M1-L1 Make a State Visible as Text（让状态变成可见文字）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 系统状态怎样变成一条可被接收方解释的文本消息 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 状态被写成串口文本消息 |
| 主要产出 | 状态到消息图、消息观察记录、最小消息约定表 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出本节的发送方、接收方观察窗口和消息内容。
2. 解释 ESP32 中的状态可以被写成 `STATE:ON` 这样的文本消息。
3. 在修改状态文字前预测 Serial Monitor 会显示什么。
4. 画出 `系统状态（System State）→ 文本消息 → 接收方解释`。
5. 当消息没有出现或含义不清时，先检查状态文字、打印代码、上传结果、Serial Monitor 和 `9600` 设置。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 确认 Arduino IDE、ESP32 board package、Board / Port 和 Serial Monitor 可用。
- 准备一套能稳定打印 `STATE:ON` 的 ESP32 示例工程。
- 确认课堂统一使用 `9600`，程序中的 `Serial.begin(9600);` 与 Serial Monitor 设置一致。
- 确认每组 USB 线是数据线，不只是充电线。
- 准备 1–2 块备用 ESP32 DevKit 或课堂统一 ESP32 开发板、若干备用 USB 数据线。
- 本节不新增外接 LED、按钮、传感器、第二块 ESP32、无线连接、网页、Raspberry Pi 或云服务。
- 课堂 PC 只作为上传程序和观察 Serial Monitor 的工具，不作为本节需要建模的通用计算设备。

### Fixed Experiment Setup（固定实验配置）

本节使用一块 ESP32 和 Arduino IDE Serial Monitor，避免把学习负担放在新接线或新设备上。

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电与连接 | USB 数据线连接课堂电脑和 ESP32 |
| 观察窗口 | Arduino IDE Serial Monitor |
| 固定速率 | `9600` |
| 状态来源 | 程序中的固定状态文字 `stateText` |
| 基准消息 | `STATE:ON` |
| 外接硬件 | 无 |
| 学生修改边界 | 只修改 `stateText` 的值，例如 `"ON"` / `"OFF"`；不改接线、不改速率、不改消息格式 |

最小连接关系：

```mermaid
flowchart LR
  ESP32[ESP32 DevKit] -- USB: 供电 / 上传 / 串口文字 --> PC[课堂电脑]
  PC --> MONITOR[Arduino IDE Serial Monitor 9600]
```

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + Serial Monitor 示例 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 产生状态并发送文本消息 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 根 | 供电、上传程序、观察串口文字 |
| Arduino IDE Serial Monitor | 每台课堂电脑 1 个 | 观察消息 |

### Safety and Classroom Management（安全与课堂管理）

- 只使用 USB 给 ESP32 供电，不使用独立电源、电池盒或电源模块。
- 学生不插拔开发板芯片，不新增跳线或外接电路。
- `9600` 是本 Mission 的固定设置，本节不让学生尝试其他速率。
- 每次只修改 `stateText` 一处，再重新上传和观察。
- 如果上传失败或端口异常，先记录现象，再请教师确认 USB 数据线、Board / Port 和开发板。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见 Serial Monitor 出现 `STATE:ON` |
| 固定配置确认 | 10 分钟 | 确认 USB、上传、Serial Monitor 和 `9600` |
| 发送方 / 消息 / 接收方 | 15 分钟 | 把串口文字看成一条消息 |
| 预测与实验 | 25 分钟 | 只改变状态文字，预测消息变化 |
| 建模与调试 | 20 分钟 | 画状态到消息图，处理没有消息或含义不清 |
| 总结 | 10 分钟 | 用自己的话说明状态怎样变成消息 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`系统状态怎样变成一条可被接收方解释的文本消息？`

在 J1-M4 中，Serial Monitor 曾经作为显示输出窗口。到了 J4，我们换一个角度看它：ESP32 是发送方，窗口暂时帮助我们观察接收方能看到的消息。重点不是学习更多 Serial API，而是看见状态、消息和解释之间的关系。

### Fixed Message Path（固定消息路径）

本节的最小消息路径是：

```text
系统状态（System State）→ 文本消息 → 接收方解释
```

课堂中的对应关系是：

```text
ESP32 程序中的状态 → Serial 打印出的文字 → 人按约定理解这条消息
```

### Micro Knowledge（微知识：消息和接收方）

它在本节课中的作用：帮助你把一行串口文字看成系统发出的一条消息。

消息是一段被发送出去、希望别人能理解的信息。`STATE:ON` 不是随便一串字母，它表示“系统状态是开启”。接收方现在先由 Serial Monitor 和观察它的人临时扮演：窗口让消息可见，人按照约定解释它。以后接收方可以换成另一块设备，但本节先不进入第二块设备或无线连接。

本节不展开：完整串口协议、无线通信、协议栈、设备地址、网络连接。

### Task 1（任务一：观察基准消息）

先使用这段程序：

```cpp
String stateText = "ON";

void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.print("STATE:");
  Serial.println(stateText);
  delay(1000);
}
```

上传后：

1. 确认 IDE 提示“上传完成 / Done uploading”。
2. 打开 Arduino IDE Serial Monitor。
3. 确认窗口速率是 `9600`。
4. 观察窗口中是否每隔大约 1 秒出现一行 `STATE:ON`。

记录第一次观察：

| 观察项 | 我看到什么 |
| --- | --- |
| 发送方是谁 |  |
| 消息内容是什么 |  |
| 接收方观察窗口是什么 |  |
| 我认为这条消息表示什么状态 |  |

### Task 2（任务二：先预测，再改变状态文字）

本节只修改第一行：

```cpp
String stateText = "ON";
```

把 `"ON"` 改成 `"OFF"` 前，先填预测。

| `stateText` 的值 | 我预测 Serial Monitor 会显示 | 实际显示 | 接收方应怎样理解 |
| --- | --- | --- | --- |
| `"ON"` |  |  |  |
| `"OFF"` |  |  |  |

修改规则：

- 只改双引号中间的状态文字。
- 保留双引号、分号、`STATE:`、`Serial.begin(9600);` 和 `delay(1000);`。
- 改完后必须重新 Upload。
- 不新增按钮、LED、传感器或无线连接。

如果 IDE 出现红色报错，先检查刚改过的第一行是不是少了双引号或分号。

### Task 3（任务三：建立最小消息约定）

接收方不能只看到文字，还要知道这条文字代表什么。用表格写出本节的约定：

| 系统状态 | 实际消息 | 约定含义 | 接收方应怎样理解 |
| --- | --- | --- | --- |
| 开启 | `STATE:ON` | 状态开启 |  |
| 关闭 | `STATE:OFF` | 状态关闭 |  |

讨论两个问题：

- 如果只看到 `ON`，接收方一定知道是哪个东西开启了吗？
- `STATE:ON` 比 `ON` 多出的 `STATE:` 帮助了什么？

本节只先看到“状态可以写成文本消息”。下一节再专门设计更清楚的消息格式。

### Model（建模）

请把今天的模型补完整：

```text
程序中的状态 __________
  ↓
文本消息 __________
  ↓
接收方解释 __________
```

也可以画成一行：

```text
系统状态（System State）→ 文本消息 → 接收方解释
```

今天的关键不是 Serial Monitor 这个工具，而是：系统状态可以被写成一条可解释的文本消息。

### Debug（调试）

如果没有看到预期消息，按下面顺序检查：

```text
状态文字 → 打印代码 → 上传结果 → USB / Port → Serial Monitor → 9600 设置 → 约定表
```

| 检查点 | 学生先看什么 | 何时请教师确认 |
| --- | --- | --- |
| 状态文字 | `stateText` 是否是你想发送的 `"ON"` 或 `"OFF"` | 不需要 |
| 打印代码 | 是否保留 `Serial.print("STATE:");` 和 `Serial.println(stateText);` | 不需要 |
| 上传结果 | IDE 是否提示“上传完成 / Done uploading” | 如果提示红色错误或一直上传失败 |
| USB / Port | 不自行拔插多次 | 请教师确认 ESP32 是否连接电脑、IDE 是否选择正确端口 |
| Serial Monitor | 窗口是否打开 | 如果窗口空白，请教师确认它是否对应当前 ESP32 |
| `9600` 设置 | 窗口右下角是否是 `9600` | 不确定时请教师确认 |
| 约定表 | 看到的消息是否能在约定表中找到含义 | 不需要 |

每次只改一处，再观察消息是否恢复或变清楚。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 给同桌看 `STATE:ON`，请他不看代码说出系统状态。
2. 把 `STATE:ON` 和 `ON` 写在纸上，比较哪条更容易被接收方理解。
3. 设计第三个状态文字，例如 `IDLE`，但仍保持格式 `STATE:IDLE`。

挑战只改变状态文字，不新增硬件、不改速率、不进入无线通信或第二块 ESP32。

### Summary（总结）

请完成三句话：

- 本节的发送方是：____。
- 本节的消息例子是：____。
- 接收方能理解消息，是因为：____。

最后再看一遍本节模型：

```text
系统状态（System State）→ 文本消息 → 接收方解释
```

系统输出不一定是灯光、声音或动作，也可以是一条让接收方理解状态的文本消息。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出 ESP32 是发送方，Serial Monitor 是接收方观察窗口。
- 学生能解释 `STATE:ON` 表示系统状态开启。
- 学生能在修改 `stateText` 前预测显示消息。
- 学生能完成最小消息约定表。
- 学生能画出 `系统状态（System State）→ 文本消息 → 接收方解释`。
- 学生看不到消息时能提出至少两个分段检查点。

## What Not To Teach（不教学内容）

本节不讲：

- 完整 Serial API、UART 原理、波特率计算、缓冲区或数据帧。
- 字符串类型的完整语法。
- 按钮、传感器、LED、蜂鸣器或外接显示屏。
- 第二块 ESP32、无线通信、Web 页面、云服务或网络协议。
- PC 作为通用计算设备的系统模型。
