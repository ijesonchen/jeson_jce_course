# J4-M2-L3 Locate a Missing Device Message（定位缺失的设备消息）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 接收设备没有反应时，怎样判断消息丢在哪一段 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 用发送端、连接、接收端和解释规则分段定位通信问题 |
| 主要产出 | 通信分段检查图、格式一致性检查表、故障证据记录 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分“发送端没有发出”“消息没有到达”“消息格式不匹配”“接收端行为输出失败”。
2. 根据发送端日志、接收端日志和 LED 行为判断问题可能在哪一段。
3. 使用固定顺序检查 `发送端 → 消息 → 连接 → 接收端 → 解释规则 → 行为输出`。
4. 在修复前先写出自己的故障预测和证据。
5. 说明为什么通信调试要分段，而不是同时乱改两块设备。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J4-M2-L2` 的两块 ESP32、TX/RX 交叉线、GND、USB 供电和接收端 LED。
- 教师课前准备一套“正常基准”程序：发送端发送 `STATE:ON`，接收端收到后打印 `RECEIVED:STATE:ON` 并点亮 LED。
- 教师准备 2 张默认学生故障卡：发送端暂停发送、发送格式写成 `STATUS:ON`。每次只启用一个故障，不同时制造多个问题。
- 教师可另备 2–3 张演示 / 扩展卡：接收端期待 `LED:ON`、教师临时断开一根指定 TX 线、LED 输出链路异常。这些不作为默认学生必做任务。
- 涉及插拔 TX/RX/GND 或 LED 方向的故障，只由教师设置和恢复；学生不随机拔线。
- 每组准备 2 块 ESP32、2 根 USB 数据线、3 根 TX/RX/GND 跳线、1 颗 LED、1 个 220Ω 或 330Ω 电阻；教师保留备用 ESP32、USB 线、LED、电阻和跳线。
- 本节不新增无线、网页、云服务、Raspberry Pi、按钮、传感器或新的外接输出。
- 课堂 PC 仍只作为上传和观察日志的工具，不作为学生需要建模的通用计算设备。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 发送设备 | ESP32 DevKit，贴 `Device A / Sender` |
| 接收设备 | ESP32 DevKit，贴 `Device B / Receiver` |
| 设备间连接 | 教师预接 TX/RX 交叉线和 GND |
| 接收端可见行为 | 外接 LED，接收端 GPIO 23，经 220Ω/330Ω 电阻到 LED 正极，LED 负极到 GND |
| 供电方式 | 两块 ESP32 各自通过 USB 数据线供电 |
| 固定速率 | USB Serial Monitor `9600`；设备间 `Serial2` 也使用 `9600` |
| 学生修改边界 | 根据故障卡只修一处：发送端开关、消息文字或接收端期待消息；硬件线由教师处理 |

本节沿用同一条消息路径：

```mermaid
flowchart LR
  A[Device A Sender] --> M[Message]
  M --> C[TX/RX/GND Connection]
  C --> B[Device B Receiver]
  B --> R[Receiver Rule]
  R --> LED[LED Behavior]
```

分段检查顺序：

```text
发送端日志 → 发送消息 → 设备间连接 → 接收端日志 → 接收端规则 → LED 行为
```

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 2 块，教师备用 1–2 块 | 发送端和接收端 |
| USB 数据线 | 每块 ESP32 1 根，每 5 组备用 1–2 根 | 供电、上传、观察日志 |
| TX/RX/GND 跳线 | 每组 3 根，教师备用 5–10 根 | 有线消息通道 |
| LED | 每组 1 颗，教师备用 5–10 颗 | 接收端行为 |
| 电阻 | 每组 1 个 220Ω 或 330Ω，教师备用 5–10 个 | LED 限流 |
| 故障卡 | 每组或教师演示 1 套 | 控制每次只出现一个故障 |
| 故障证据记录表 | 每名学生 1 张 | 写预测、证据和修复结果 |

### Safety and Classroom Management（安全与课堂管理）

- 两块 ESP32 只使用 USB 供电，不连接外部电源。
- 学生不自行连接或断开 `5V`、`VIN`、`3V3`。
- 学生不随机拔 TX/RX/GND；硬件故障卡由教师设置。
- LED 必须串联 220Ω 或 330Ω 电阻，不直接接 GPIO 和 GND。
- 每次故障只改变一处，修复后恢复正常基准，再进入下一张故障卡。
- 主线只要求完成发送端暂停和格式不一致两类故障。连接断开、接收端期待消息改错和 LED 输出故障只作为教师演示或扩展。
- 沿用 L1 的“双日志观察协议”：每次判断前，学生至少记录同一轮的 `SENT:`、`RECEIVED:` 和 `BEHAVIOR:` 证据；如果不能同时显示两个窗口，教师按顺序展示同一轮证据。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 恢复正常基准 | 10 分钟 | 确认正常时发送端、接收端和 LED 都有证据 |
| 建立分段检查图 | 15 分钟 | 把通信拆成发送、消息、连接、接收、规则、行为 |
| 故障预测 | 15 分钟 | 看故障现象前先预测可能位置 |
| 对照实验 | 25 分钟 | 每次只处理一张默认学生故障卡并记录证据 |
| 教师演示或格式一致性检查 | 15 分钟 | 用一张演示卡或纸面表格区分消息到达但格式不匹配 |
| 总结 | 10 分钟 | 用自己的话说明通信调试的顺序 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`接收设备没有反应时，怎样判断消息丢在哪一段？`

前两节课中，我们已经看到一块 ESP32 可以发消息，另一块 ESP32 可以收到消息并点亮 LED。今天不追求做更复杂的作品。我们故意让系统出现小故障，再用证据判断问题在哪一段。

### Known-good Baseline（正常基准）

先确认正常系统应该是什么样。

| 位置 | 正常证据 |
| --- | --- |
| 发送端日志 | `SENT:STATE:ON` |
| 接收端日志 | `RECEIVED:STATE:ON` |
| 接收端规则 | `STATE:ON` 匹配 LED 亮 |
| 接收端行为 | LED 亮 |

只有先知道正常证据，后面才知道缺了哪一段。

### Micro Knowledge（微知识：通信故障要分段看）

它在本节课中的作用：帮助你把“没有反应”拆成几个可检查的位置。

接收端没有反应，不一定说明接收端坏了。可能是发送端根本没发，可能是消息发错了，可能是连接没有把消息送到，可能是接收端收到后规则不匹配，也可能是 LED 输出链路有问题。工程调试不是一次改很多地方，而是根据证据缩小范围。发送端日志、接收端日志和 LED 行为就是本节最重要的证据。

本节不展开：可靠传输、重试机制、握手、网络诊断工具、协议栈。

### Task 1（任务一：画出分段检查图）

先把今天要检查的链路写完整：

```text
Device A 发送端
  ↓
发送消息
  ↓
TX/RX/GND 连接
  ↓
Device B 接收端读到消息
  ↓
接收端解释规则
  ↓
LED 行为
```

在图上标出每一段的证据：

| 分段 | 可观察证据 |
| --- | --- |
| 发送端 |  |
| 发送消息 |  |
| 连接 |  |
| 接收端 |  |
| 解释规则 |  |
| LED 行为 |  |

### Task 2（任务二：使用正常基准程序）

发送端基准程序：

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

const bool sendMessage = true;
String messageText = "STATE:ON";

HardwareSerial deviceLink(2);

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
}

void loop() {
  if (sendMessage) {
    Serial.print("SENT:");
    Serial.println(messageText);
    deviceLink.println(messageText);
  } else {
    Serial.println("SENT:SKIPPED");
  }

  delay(1000);
}
```

接收端基准程序：

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;
const int ledPin = 23;

String expectedOnMessage = "STATE:ON";

HardwareSerial deviceLink(2);

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, LOW);
}

void loop() {
  if (deviceLink.available()) {
    String incoming = deviceLink.readStringUntil('\n');
    incoming.trim();

    Serial.print("RECEIVED:");
    Serial.println(incoming);

    if (incoming == expectedOnMessage) {
      digitalWrite(ledPin, HIGH);
      Serial.println("BEHAVIOR:LED_ON");
    } else {
      digitalWrite(ledPin, LOW);
      Serial.println("BEHAVIOR:NO_MATCH");
    }
  }
}
```

正常记录：

| 证据 | 我看到什么 |
| --- | --- |
| 发送端日志 |  |
| 接收端日志 |  |
| 接收端行为日志 |  |
| LED 状态 |  |

### Task 3（任务三：故障卡预测）

教师每次只启用一张故障卡。看到现象后，先预测位置，再动手修复。

默认学生故障卡只使用 A 和 B。C、D、E 由教师演示或作为扩展，不进入本节默认通过要求。

| 故障卡 | 可能现象 | 我预测问题在哪一段 | 我需要看哪些证据 |
| --- | --- | --- | --- |
| A: 发送端暂停发送 | 发送端显示 `SENT:SKIPPED`，接收端没有新消息 |  |  |
| B: 发送消息格式改错 | 接收端收到 `STATUS:ON`，但显示 `NO_MATCH` |  |  |

故障卡 E 只由教师演示或处理。学生可以判断位置，但不需要自行拆 LED。

教师演示 / 扩展卡只看现象和定位段，不作为学生必填表：

| 故障卡 | 可能现象 | 定位段 |
| --- | --- | --- |
| C: 教师断开 A TX → B RX | 发送端有 `SENT:STATE:ON`，接收端没有新消息 | 设备间连接 |
| D: 接收端期待消息改错 | 接收端收到 `STATE:ON`，但显示 `NO_MATCH` | 接收端解释规则 |
| E: LED 输出链路异常 | 接收端显示 `BEHAVIOR:LED_ON`，但 LED 不亮 | 行为输出 |

### Task 4（任务四：按证据定位并修复）

每张故障卡使用同一张记录表：

| 项目 | 记录 |
| --- | --- |
| 故障卡编号 |  |
| 我看到的发送端日志 |  |
| 我看到的接收端日志 |  |
| 我看到的接收端行为 |  |
| 我预测问题位置 |  |
| 我的证据 |  |
| 只修哪一处 |  |
| 修复后正常证据 |  |

可修复位置：

| 问题位置 | 只修哪一处 | 谁来处理 |
| --- | --- | --- |
| 发送端暂停发送 | 把发送端 `sendMessage` 改回 `true` | 学生在教师确认端口后上传发送端 |
| 发送格式改错 | 把发送端 `messageText` 改回 `"STATE:ON"` | 学生上传发送端 |

教师演示或扩展讨论中，如果出现连接断开、接收端期待消息改错或 LED 输出链路异常，由教师处理或只做纸面定位，不能挤占主线记录时间。

每次修复后，必须重新看到正常基准：

```text
SENT:STATE:ON
RECEIVED:STATE:ON
BEHAVIOR:LED_ON
LED 亮
```

### Task 5（任务五：格式一致性检查）

有些故障不是“消息没到”，而是“消息到了但格式不匹配”。请完成这张表：

| 发送端消息 | 接收端期待 | 接收端是否收到 | 是否匹配 | 接收端行为 | 用途 |
| --- | --- | --- | --- | --- | --- |
| `STATE:ON` | `STATE:ON` |  |  |  | 主线 |
| `STATUS:ON` | `STATE:ON` |  |  |  | 主线 |
| `STATE:ON` | `LED:ON` |  |  |  | 教师演示 / 扩展 |

讨论：

- `STATUS:ON` 到达接收端了吗？
- 如果接收端显示 `RECEIVED:STATUS:ON`，问题还在连接上吗？
- 为什么“收到消息”和“正确匹配规则”是两件不同的事？

### Model（建模）

请把今天的故障定位模型补完整：

```text
没有反应
  ↓
发送端是否有 SENT? __________
  ↓
接收端是否有 RECEIVED? __________
  ↓
收到的消息是否匹配规则? __________
  ↓
行为日志是否出现? __________
  ↓
LED 输出是否正常? __________
```

再写一句总结：

```text
接收端没有反应时，我不会先乱改代码，而是先找缺失的________。
```

### Debug Rules（调试规则）

本节调试只遵守三条规则：

1. 先看证据，再改东西。
2. 每次只改一处。
3. 修复后回到正常基准。

| 如果看到 | 优先判断 | 不要先做什么 |
| --- | --- | --- |
| 发送端没有 `SENT:STATE:ON` | 发送端没有发出正确消息 | 不要先拔接收端线 |
| 发送端有 `SENT:STATE:ON`，接收端没有 `RECEIVED:` | 连接或接收端读取问题 | 不要先改消息格式 |
| 接收端有 `RECEIVED:STATUS:ON`，但 `NO_MATCH` | 格式不一致 | 不要说“消息丢了” |
| 接收端有 `BEHAVIOR:LED_ON`，LED 不亮 | LED 输出链路 | 不要先改发送端 |

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 教师只展示发送端日志和接收端日志，不展示故障卡。你判断问题在哪一段。
2. 设计一张新的故障卡，但只能改变一处，并写出应该出现的证据。
3. 给同桌一段故障记录，请他画出问题位置。

挑战不新增无线、网页、按钮、传感器或新硬件。

### Summary（总结）

请完成三句话：

- 接收端没有反应，可能不是接收端坏了，也可能是：____。
- 如果接收端收到了 `STATUS:ON`，但期待 `STATE:ON`，问题属于：____。
- 我修复通信问题时，每次只改一处，是为了：____。

最后再看一遍本节模型：

```text
发送端 → 消息 → 连接 → 接收端 → 解释规则 → 行为输出
```

通信调试不是猜哪里坏了，而是沿着模型找证据。证据告诉我们消息是没有发出、没有到达、格式不匹配，还是行为输出出了问题。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能画出发送端、消息、连接、接收端、解释规则和行为输出的检查链。
- 学生能根据 `SENT:`、`RECEIVED:`、`BEHAVIOR:` 和 LED 状态判断可能故障段。
- 学生能区分“消息没有到达”和“消息到达但格式不匹配”。
- 学生能完成格式一致性检查表。
- 学生能在修复前写出预测和证据。
- 学生能坚持每次只改一处，修复后回到正常基准。

## What Not To Teach（不教学内容）

本节不讲：

- 完整 UART 原理、网络协议、可靠传输、重试机制、握手或设备地址。
- Wi-Fi、HTTP、MQTT、网页、云服务或多设备网络诊断。
- 复杂 LED 电路、电气测量、示波器或逻辑分析仪。
- 按钮、传感器、蜂鸣器、显示屏或新的输入输出器件。
- Raspberry Pi、Linux、PC 通用计算设备模型。
- 生产级异常处理或安全通信。
