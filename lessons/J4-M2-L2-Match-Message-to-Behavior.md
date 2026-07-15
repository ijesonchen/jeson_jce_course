# J4-M2-L2 Match Message to Behavior（让消息对应行为）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 接收设备怎样把收到的消息匹配成自己的行为 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 接收端解释规则决定收到消息后的行为 |
| 主要产出 | 发送 / 接收 / 行为对照表、接收端规则表、规则改变预测记录 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 说明接收端不是只“看到消息”，还要按规则解释消息。
2. 把 `STATE:ON` / `STATE:OFF` 和接收端 LED 行为对应起来。
3. 在改变接收端解释规则前预测同一条消息会触发什么行为。
4. 完成 `发送消息 → 接收端输入 → 解释规则 → 接收端行为` 对照表。
5. 遇到接收端行为不符合预期时，先检查消息、规则表和接收端日志，而不是先改发送端或接线。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J4-M2-L1` 的两块 ESP32、TX/RX 交叉线、GND 和 USB 供电路径。
- 教师课前确认两块 ESP32 都能上传程序并打印日志。
- 接收端固定使用一颗外接 LED 作为可见行为，由教师预搭建或预检查。
- LED 固定接线：接收端 `GPIO 23 → 220Ω/330Ω 电阻 → LED 正极`，`LED 负极 → GND`。
- 每组准备 1 颗 5mm LED、1 个 220Ω 或 330Ω 电阻、2 根跳线；教师备用 5–10 颗 LED、5–10 个同规格电阻和 5–10 根跳线。
- 教师确认 LED 方向、电阻位置、GND、GPIO 23 和 USB 供电；学生本节不独立设计接线。
- 发送端程序保持固定，自动交替发送 `STATE:ON` 和 `STATE:OFF`。
- 学生只修改接收端 `reverseBehavior` 的值；不修改发送端消息、不改引脚、不改连接方式。
- 本节不新增按钮、传感器、无线、网页、云服务、Raspberry Pi 或 PC 系统模型。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 发送设备 | ESP32 DevKit，贴 `Device A / Sender` |
| 接收设备 | ESP32 DevKit，贴 `Device B / Receiver` |
| 设备间连接 | 教师预接 TX/RX 交叉线和 GND |
| 接收端可见行为 | 外接 LED，固定在接收端 GPIO 23 |
| LED 限流 | 220Ω 或 330Ω 电阻，课堂统一一种规格 |
| 供电方式 | 两块 ESP32 各自通过 USB 数据线供电 |
| 固定速率 | USB Serial Monitor `9600`；设备间 `Serial2` 也使用 `9600` |
| 学生修改边界 | 只改接收端 `const bool reverseBehavior = false;` 中的 `false / true` |

最小连接关系：

```mermaid
flowchart LR
  A[Device A Sender<br/>ESP32] -- STATE:ON / STATE:OFF --> B[Device B Receiver<br/>ESP32]
  B -- GPIO 23 --> R[220Ω/330Ω 电阻]
  R --> LED[外接 LED]
  LED --> GND[GND]
  A -- USB log --> PCA[发送端日志]
  B -- USB log --> PCB[接收端日志]
```

接收端 LED 固定接线：

```text
接收端 ESP32 GPIO 23 → 220Ω/330Ω 电阻 → LED 正极
LED 负极 → 接收端 GND
```

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 2 块，教师备用 1–2 块 | 发送端和接收端 |
| USB 数据线 | 每块 ESP32 1 根，每 5 组备用 1–2 根 | 供电、上传、观察日志 |
| TX/RX/GND 跳线 | 每组 3 根，教师备用 5–10 根 | 两块 ESP32 之间的消息通道 |
| LED | 每组 1 颗，教师备用 5–10 颗 | 接收端可见行为 |
| 电阻 | 每组 1 个 220Ω 或 330Ω，教师备用 5–10 个 | LED 限流 |
| 接收端规则卡 | 每组 1 张或教师投屏 | 记录消息和行为对应关系 |

### Safety and Classroom Management（安全与课堂管理）

- 两块 ESP32 只使用 USB 供电，不连接外部电源。
- LED 必须串联电阻，不让 LED 直接接 GPIO 和 GND。
- 学生如果参与插 LED，必须在教师检查方向、电阻和 GND 后再通电；默认建议教师课前预搭建或课堂统一检查。
- 不使用板载 LED 作为默认观察对象，因为不同 ESP32 开发板的板载 LED 引脚不统一。
- 本节不让学生同时修改发送端消息和接收端规则。
- 如果 LED 不亮但接收端日志正常，先检查接收端规则和 LED 输出链路；不要先改设备间 TX/RX 连接。
- 沿用 L1 的“双日志观察协议”：学生至少要记录同一轮的 `SENT:`、`RECEIVED:` 和 `BEHAVIOR:` 三条证据，再判断消息、规则和行为之间的关系。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复现双设备消息 | 10 分钟 | 确认发送端和接收端日志都能看到消息 |
| 观察默认行为 | 15 分钟 | 看见 `STATE:ON` / `STATE:OFF` 对应 LED 亮灭 |
| 规则表建模 | 20 分钟 | 把消息、接收端输入、解释规则和行为写成表 |
| 预测与实验 | 25 分钟 | 只改变接收端解释规则，预测 LED 行为 |
| 调试与取舍 | 10 分钟 | 区分消息问题、规则问题和 LED 输出问题 |
| 总结 | 10 分钟 | 用自己的话说明接收端如何把消息变成行为 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`接收设备怎样把收到的消息匹配成自己的行为？`

L1 已经看到一块 ESP32 可以把消息发给另一块 ESP32。今天不改变连接方式，也不进入无线通信。我们只观察接收端做的一件事：它按自己的规则解释消息，并产生可见行为。

### Fixed Message Path（固定消息路径）

本节模型是：

```text
发送消息 → 接收端输入 → 接收端解释规则 → 接收端行为
```

课堂中的对应关系是：

```text
STATE:ON / STATE:OFF → 接收端读到文字 → 规则表匹配 → LED 亮 / 灭
```

### Micro Knowledge（微知识：接收端解释规则）

它在本节课中的作用：帮助你理解为什么同一条消息不一定自动等于同一种行为。

接收端收到 `STATE:ON` 后，还需要有一条规则告诉它该做什么。规则可以写成表：收到 `STATE:ON` 时 LED 亮，收到 `STATE:OFF` 时 LED 灭。如果规则反过来，同样的消息会产生不同的行为。通信系统里，消息和解释规则必须一起看，接收端才不会乱反应。

本节不展开：自动解析器、复杂状态机、无线通信、可靠传输、协议栈。

### Task 1（任务一：观察默认规则）

发送端使用固定程序，自动交替发送两条消息。本节不修改发送端。

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

HardwareSerial deviceLink(2);
bool stateOn = true;

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
}

void loop() {
  String messageText = stateOn ? "STATE:ON" : "STATE:OFF";

  Serial.print("SENT:");
  Serial.println(messageText);
  deviceLink.println(messageText);

  stateOn = !stateOn;
  delay(3000);
}
```

接收端使用默认规则：

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;
const int ledPin = 23;

const bool reverseBehavior = false;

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

    if (incoming == "STATE:ON") {
      digitalWrite(ledPin, reverseBehavior ? LOW : HIGH);
      Serial.println(reverseBehavior ? "BEHAVIOR:LED_OFF" : "BEHAVIOR:LED_ON");
    } else if (incoming == "STATE:OFF") {
      digitalWrite(ledPin, reverseBehavior ? HIGH : LOW);
      Serial.println(reverseBehavior ? "BEHAVIOR:LED_ON" : "BEHAVIOR:LED_OFF");
    } else {
      Serial.println("BEHAVIOR:NO_MATCH");
    }
  }
}
```

观察并记录：

| 发送端日志 | 接收端收到 | 接收端日志中的行为 | LED 实际状态 | 是否符合默认规则 |
| --- | --- | --- | --- | --- |
| `SENT:STATE:ON` | `STATE:ON` |  |  |  |
| `SENT:STATE:OFF` | `STATE:OFF` |  |  |  |

默认规则表：

| 收到的消息 | 接收端解释 | 接收端行为 |
| --- | --- | --- |
| `STATE:ON` | 状态开启 | LED 亮 |
| `STATE:OFF` | 状态关闭 | LED 灭 |

### Task 2（任务二：预测规则反转后的行为）

现在只改变接收端这一行：

```cpp
const bool reverseBehavior = false;
```

把 `false` 改成 `true` 前，先预测：

| 收到的消息 | 默认规则下行为 | 我预测 `reverseBehavior = true` 后行为 | 实际行为 |
| --- | --- | --- | --- |
| `STATE:ON` | LED 亮 |  |  |
| `STATE:OFF` | LED 灭 |  |  |

修改规则：

- 只改接收端 `reverseBehavior` 的 `false / true`。
- 改完后只上传到接收端。
- 不改发送端程序。
- 不改 `STATE:ON` / `STATE:OFF` 消息文字。
- 不改 LED 接线、TX/RX/GND 或速率。

这样做是为了让我们看清：消息没有变，接收端解释规则变了，行为就会变。

### Task 3（任务三：完成发送 / 接收 / 行为对照表）

把观察结果写成表格：

| 发送端消息 | 接收端读到 | 接收端规则 | 接收端行为 | 我认为变化发生在哪一段 |
| --- | --- | --- | --- | --- |
| `STATE:ON` |  | 默认规则 |  |  |
| `STATE:OFF` |  | 默认规则 |  |  |
| `STATE:ON` |  | 反转规则 |  |  |
| `STATE:OFF` |  | 反转规则 |  |  |

讨论：

- 哪些行的消息相同，但行为不同？
- 为什么不能只看发送端消息就判断最终行为？
- 接收端日志中的 `RECEIVED:` 和 `BEHAVIOR:` 分别帮助我们观察哪一段？

### Model（建模）

请补完整本节模型：

```text
发送端消息 __________
  ↓
接收端读到输入 __________
  ↓
接收端解释规则 __________
  ↓
接收端行为 __________
```

再把规则写成一张最小表：

| 消息 | 默认规则行为 | 反转规则行为 |
| --- | --- | --- |
| `STATE:ON` |  |  |
| `STATE:OFF` |  |  |

今天的关键不是 LED 本身，而是接收端怎样把消息匹配成行为。

### Debug（调试）

如果接收端行为不符合预期，按下面顺序检查：

```text
接收端日志 → 消息内容 → 接收端规则 → LED 输出链路 → 发送端日志 → 设备间连接
```

| 现象 | 可能在哪一段 | 先检查什么 |
| --- | --- | --- |
| 接收端没有 `RECEIVED:` | 消息没有到达接收端 | 发送端日志和设备间连接 |
| 接收端有 `RECEIVED:`，但 LED 行为不对 | 接收端解释规则 | `reverseBehavior` 和规则表 |
| 接收端有 `BEHAVIOR:LED_ON`，但 LED 不亮 | LED 输出链路 | GPIO 23、电阻、LED 方向、GND，请教师确认 |
| 发送端没有 `SENT:` | 发送端程序或上传 | 是否上传到发送端，端口是否正确 |

每次只改一处。不要同时改发送消息、接收规则和 LED 接线，否则很难判断行为为什么变化。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 让同桌只看接收端日志和 LED，判断当前是默认规则还是反转规则。
2. 在纸上设计第三条消息 `STATE:BLINK`，写出接收端可以怎样反应。本节不写代码实现闪烁。
3. 画出“消息正确但行为不对”的故障位置，并说明为什么它更像规则问题，而不是连接问题。

挑战只围绕接收端解释规则，不新增按钮、传感器、无线或网页。

### Summary（总结）

请完成三句话：

- 接收端收到消息后，还需要用：____ 来解释。
- 同一条 `STATE:ON` 可以触发不同 LED 行为，是因为：____。
- 如果接收端行为不对，我会先比较：____ 和 ____。

最后再看一遍本节模型：

```text
发送消息 → 接收端输入 → 接收端解释规则 → 接收端行为
```

一个设备通知另一个设备，不只是把文字送过去。接收设备还要用自己的规则把消息变成行为。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能说明接收端日志中的 `RECEIVED:` 表示收到的输入，`BEHAVIOR:` 表示接收端行为。
- 学生能把同一轮 `SENT:`、`RECEIVED:`、`BEHAVIOR:` 和 LED 证据放在一张表中比较。
- 学生能把 `STATE:ON` / `STATE:OFF` 与 LED 亮灭对应起来。
- 学生能在修改 `reverseBehavior` 前预测行为变化。
- 学生能完成发送 / 接收 / 行为对照表。
- 学生能解释消息相同但行为不同，是因为接收端解释规则变了。
- 学生能区分消息没到、规则不对和 LED 输出链路故障。

## What Not To Teach（不教学内容）

本节不讲：

- 完整 LED 电路理论、GPIO 电气细节或板载 LED 差异。
- 自动解析程序、复杂状态机、数据结构或完整 C++ 语法。
- 无线、Wi-Fi、HTTP、MQTT、网页、云服务或多设备网络。
- 按钮、传感器、蜂鸣器、显示屏或新的输入器件。
- Raspberry Pi、Linux、PC 通用计算设备模型。
- 生产级通信可靠性、重试机制、握手或设备地址。
