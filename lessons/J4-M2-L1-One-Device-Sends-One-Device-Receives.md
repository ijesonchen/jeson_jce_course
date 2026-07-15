# J4-M2-L1 One Device Sends, One Device Receives（一个设备发送，一个设备接收）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 一个设备发出的消息怎样成为另一个设备的输入 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 接收方从人看 Serial Monitor 变成另一块 ESP32 读取消息 |
| 主要产出 | 双系统信息流图、发送 / 接收对照表、设备角色标记 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分发送设备、接收设备、消息和观察窗口。
2. 说明 `STATE:ON` 不只是显示给人看，也可以被另一块设备读取。
3. 在修改发送消息前预测接收端日志会显示什么。
4. 画出 `Device A State → Message → Device B Input → Device B Log`。
5. 当接收端没有看到消息时，先检查发送端日志、消息内容、连接和接收端日志，而不是先改无线或换硬件。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 准备两块 ESP32 DevKit 或课堂统一 ESP32 开发板，并贴上 `Device A / Sender`、`Device B / Receiver` 标签。
- 教师课前上传发送端程序和接收端程序，确认两块板都能通过 USB 独立供电并打印日志。
- 教师预接或半成品固定 TX/RX 交叉线和 GND：`A TX2 GPIO 17 → B RX2 GPIO 16`，`B TX2 GPIO 17 → A RX2 GPIO 16`，`A GND ↔ B GND`。
- 默认不连接两块板的 `5V`、`VIN` 或 `3V3`，两块 ESP32 分别由 USB 供电。
- 确认 Arduino IDE 的 Board / Port 可用，Serial Monitor 使用 `9600`。
- 准备 1–2 块备用 ESP32、每 5 组备用 1–2 根 USB 数据线、教师备用 5–10 根公对母或公对公跳线。
- 本节不新增无线、网页、云服务、Raspberry Pi、按钮、传感器或接收端 LED。
- 课堂 PC 只作为上传程序和观察两端日志的工具，不作为本节需要建模的通用计算设备。

### Fixed Experiment Setup（固定实验配置）

本节使用两块 ESP32 的有线半成品通信装置。学生主要观察、预测、修改发送端消息文字和完成模型图；不独立排复杂接线。

| 项目 | 固定选择 |
| --- | --- |
| 发送设备 | ESP32 DevKit，贴 `Device A / Sender` |
| 接收设备 | ESP32 DevKit，贴 `Device B / Receiver` |
| 开发环境 | ESP32 + Arduino IDE |
| 供电方式 | 两块 ESP32 各自通过 USB 数据线供电 |
| 设备间连接 | 教师预接 TX/RX 交叉线和 GND |
| 固定速率 | USB Serial Monitor `9600`；设备间 `Serial2` 也使用 `9600` |
| 基准消息 | `STATE:ON` |
| 学生修改边界 | 只修改发送端 `messageText` 的值；不改接收端程序、不改引脚、不改速率、不改连接方式 |

最小连接关系：

```mermaid
flowchart LR
  A[Device A Sender<br/>ESP32] -- Serial2 message<br/>STATE:ON --> B[Device B Receiver<br/>ESP32]
  A -- USB log --> PCA[课堂 PC / 发送端日志]
  B -- USB log --> PCB[课堂 PC / 接收端日志]
```

教师预接线说明：

| 连接 | 固定引脚 | 说明 |
| --- | --- | --- |
| A 发送到 B | A `GPIO 17 TX2` → B `GPIO 16 RX2` | B 读取 A 发出的消息 |
| B 发送到 A | B `GPIO 17 TX2` → A `GPIO 16 RX2` | 本节可保留为半成品交叉线，不作为学生观察重点 |
| 共地 | A `GND` ↔ B `GND` | 两块板需要共同参考地 |
| 禁止连接 | `5V` / `VIN` / `3V3` | 不连接两块板的电源脚 |

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 2 块，教师备用 1–2 块 | 发送端和接收端 |
| USB 数据线 | 每块 ESP32 1 根，每 5 组备用 1–2 根 | 供电、上传、观察日志 |
| TX/RX/GND 跳线 | 每组 3 根，教师备用 5–10 根 | 两块 ESP32 之间的有线消息通道 |
| 课堂 PC / Arduino IDE | 每组或教师演示 1 台 | 上传程序、观察 Serial Monitor |
| 角色标签纸 | 每组 2 张 | 标记发送端和接收端，减少混淆 |

### Safety and Classroom Management（安全与课堂管理）

- 两块 ESP32 只使用 USB 供电，不使用外部电源或电池盒。
- 学生不连接或断开 `5V`、`VIN`、`3V3`。
- 学生不自行更换 TX/RX 引脚；连接问题由教师按固定图检查。
- 教师必须安排一次“双日志观察”：优先使用两个已标记的 Serial Monitor 窗口同时显示 `Device A / Sender Log` 和 `Device B / Receiver Log`；如果设备或电脑限制不能同时显示，教师用投屏或切换端口按顺序展示同一轮的发送端和接收端日志。
- 每次只改发送端 `messageText` 一处，再重新 Upload 到发送端。
- 接收端程序在本节保持不变，避免同时改变发送方和接收方。

### Dual-log Observation Protocol（双日志观察协议）

本节的证据必须同时包含发送端和接收端。USB Serial Monitor 是观察窗口，不是本节真正的接收设备。

| 证据位置 | 窗口标签 | 必须看到的文字 | 说明 |
| --- | --- | --- | --- |
| Device A / Sender | `Sender Log` | `SENT:STATE:ON` | 说明发送设备把消息发出 |
| Device B / Receiver | `Receiver Log` | `RECEIVED:STATE:ON` | 说明接收设备把消息读到 |

如果不能同时显示两个窗口，教师按“先 Sender Log，后 Receiver Log”的顺序展示同一条消息证据。学生记录表必须同时写下 `SENT:` 和 `RECEIVED:` 两行；只看到一个窗口时，不进入最终判断。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复习 J4-M1 | 10 分钟 | 回忆 `STATE:ON` 是一条消息，不只是普通文字 |
| 认识双设备配置 | 15 分钟 | 标出发送设备、接收设备、消息路径和日志窗口 |
| 观察基准消息 | 15 分钟 | 看见发送端发出、接收端收到同一条消息 |
| 预测与实验 | 25 分钟 | 只改发送端消息文字，预测接收端日志 |
| 建模与调试 | 15 分钟 | 画双系统信息流图，建立分段检查顺序 |
| 总结 | 10 分钟 | 用自己的话说明一个设备的输出如何成为另一个设备的输入 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`一个设备发出的消息怎样成为另一个设备的输入？`

J4-M1 中，ESP32 把 `STATE:ON` 打印到 Serial Monitor，人来解释这条消息。今天接收方换成另一块 ESP32。Serial Monitor 仍然存在，但它只帮助我们看见两块设备内部发生了什么。

### Fixed Message Path（固定消息路径）

本节的主模型是：

```text
Device A State → Message → Device B Input → Device B Log
```

课堂中的对应关系是：

```text
发送端程序中的状态 → Serial2 发出的文本消息 → 接收端读到的输入 → 接收端打印收到的内容
```

### Micro Knowledge（微知识：设备之间的发送和接收）

它在本节课中的作用：帮助你把“串口文字”从人的观察窗口迁移到两个设备之间的消息。

发送端把一条消息放到连接线上，接收端从连接线上读取这条消息。对接收端来说，来自另一块板子的 `STATE:ON` 就像一个新的输入。USB Serial Monitor 只是观察工具，它让人看到发送端和接收端各自打印了什么。真正的通信关系发生在两块 ESP32 之间。

本节不展开：UART 数据帧、波特率计算、无线通信、网络协议、设备地址。

### Task 1（任务一：给设备贴角色）

先不要改代码。请在实验台上指出：

| 角色 | 这节课中是谁 | 我怎么认出来 |
| --- | --- | --- |
| 发送设备 |  |  |
| 接收设备 |  |  |
| 消息 |  |  |
| 发送端观察窗口 |  |  |
| 接收端观察窗口 |  |  |

如果你只说“两个板子都插在电脑上”，还不够。请说清楚哪一块负责发消息，哪一块负责读消息。

### Task 2（任务二：观察基准消息）

发送端使用这段程序。教师可以课前上传，学生只需要看懂可以修改的位置。

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

HardwareSerial deviceLink(2);
String messageText = "STATE:ON";

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
}

void loop() {
  Serial.print("SENT:");
  Serial.println(messageText);

  deviceLink.println(messageText);
  delay(1000);
}
```

接收端使用这段程序。本节不修改它。

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

HardwareSerial deviceLink(2);

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
}

void loop() {
  if (deviceLink.available()) {
    String incoming = deviceLink.readStringUntil('\n');
    incoming.trim();

    Serial.print("RECEIVED:");
    Serial.println(incoming);
  }
}
```

观察时填写：

| 观察点 | 我看到什么 |
| --- | --- |
| 发送端日志是否出现 `SENT:STATE:ON` |  |
| 接收端日志是否出现 `RECEIVED:STATE:ON` |  |
| 两端看到的消息是否一致 |  |
| 这条消息从哪块设备到哪块设备 |  |

如果只看到接收端日志，也可以先记录接收端。教师再用投屏或切换端口展示发送端日志。

### Task 3（任务三：先预测，再改变发送消息）

本节只修改发送端这一行：

```cpp
String messageText = "STATE:ON";
```

把 `"STATE:ON"` 改成 `"STATE:OFF"` 前，先预测接收端会看到什么。

| 发送端 `messageText` | 我预测发送端日志 | 我预测接收端日志 | 实际接收端日志 | 是否一致 |
| --- | --- | --- | --- | --- |
| `"STATE:ON"` |  |  |  |  |
| `"STATE:OFF"` |  |  |  |  |

修改规则：

- 只改发送端 `messageText` 双引号中的整条消息。
- 改完后只上传到发送端。
- 不改接收端程序。
- 不改 `rxPin`、`txPin`、`Serial.begin(9600);` 或 `deviceLink.begin(...)`。
- 不拔插 TX/RX/GND 跳线；如怀疑连接问题，请教师按固定图检查。

### Task 4（任务四：把“人看消息”改成“设备收消息”）

比较 J4-M1 和今天的实验：

| 场景 | 发送方 | 接收方 | 消息在哪里可见 | 谁解释消息 |
| --- | --- | --- | --- | --- |
| J4-M1 Serial Message |  |  |  |  |
| J4-M2-L1 Device to Device |  |  |  |  |

讨论两个问题：

- Serial Monitor 还在，为什么我们说接收方已经变成另一块设备？
- 接收端日志中的 `RECEIVED:STATE:ON` 说明接收端读到了什么输入？

### Model（建模）

请补完整本节的双系统信息流图：

```text
Device A 状态 __________
  ↓
Device A 发送消息 __________
  ↓
设备间连接 __________
  ↓
Device B 读到输入 __________
  ↓
Device B 打印日志 __________
```

也可以画成一行：

```text
Device A State → Message → Device B Input → Device B Log
```

今天的关键不是多了一块板子，而是：一个系统的输出消息可以成为另一个系统的输入。

### Debug（调试）

如果接收端没有看到预期消息，按下面顺序检查：

```text
发送端日志 → 发送消息内容 → 设备间连接 → 接收端日志 → 接收端程序
```

| 检查点 | 学生先看什么 | 何时请教师确认 |
| --- | --- | --- |
| 发送端日志 | 是否出现 `SENT:...` | 如果发送端没有日志或上传失败 |
| 发送消息内容 | `messageText` 是否是你想发送的文字 | 不需要 |
| 设备间连接 | 不自行拔插，只看角色标签和固定线是否明显松动 | 请教师按 TX/RX/GND 固定图检查 |
| 接收端日志 | 是否出现 `RECEIVED:...` | 如果窗口空白或端口不确定 |
| 接收端程序 | 本节不修改接收端 | 如果教师确认发送端正常但接收端仍无消息 |

不要把本节故障直接叫作“网络坏了”。今天没有无线网络，只有发送端、消息、连接、接收端和解释顺序。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 把发送消息改成 `STATE:READY`，预测接收端日志。
2. 请同桌只看接收端日志，判断发送端发了什么。
3. 在纸上画出“如果接收端没有日志，可能是哪一段出了问题”。

挑战仍然只改发送端消息文字，不新增无线、按钮、LED、网页或云服务。

### Summary（总结）

请完成三句话：

- 本节的发送设备是：____。
- 本节的接收设备是：____。
- 一个设备的输出可以成为另一个设备的输入，是因为：____。

最后再看一遍本节模型：

```text
Device A State → Message → Device B Input → Device B Log
```

通信不是把文字显示给人看这么简单。一个设备发出的消息，也可以被另一个设备读到，并成为它接下来行动的输入。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出发送端、接收端和设备间消息通道。
- 学生能解释 Serial Monitor 是观察工具，不是本节真正的接收设备。
- 学生能在记录表中同时写出同一轮消息的 `SENT:` 和 `RECEIVED:` 证据。
- 学生能在修改 `messageText` 前预测接收端日志。
- 学生能完成发送 / 接收对照表。
- 学生能画出 `Device A State → Message → Device B Input → Device B Log`。
- 学生在接收端没有消息时能提出至少两个分段检查点。

## What Not To Teach（不教学内容）

本节不讲：

- 完整 UART 原理、数据帧、校验位、缓冲区或波特率计算。
- 无线、Wi-Fi、HTTP、MQTT、网页、云服务或多设备网络。
- 按钮、传感器、接收端 LED 或新输出元件。
- Raspberry Pi、Linux、PC 通用计算设备模型。
- 生产级可靠传输、重试机制、握手或设备地址。
