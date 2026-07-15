# J4-EX-M2-L1 SOS Message Triggers an Alert（求救信号（SOS）消息触发警报）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 远端状态怎样通过消息触发接收端反馈 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | `BEACON:OK` / `BEACON:SOS` 两种消息让接收端产生不同反馈 |
| 主要产出 | 救援信标消息记录表、发送 / 接收 / 解释 / 输出分段检查图 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

本节是 `J4-EX-M2 Rescue Beacon Relay` 的第一节探索课。它只观察一件事：远端信标状态被写成消息后，接收端怎样根据消息决定是否报警。

默认模型是：

```text
Remote Beacon State → BEACON Message → Receiver Interpretation → Alert Feedback
```

本节不做真实救援系统，不接震动 / 倾斜传感器，不使用无线、GPS、云服务、手机 App 或第三块设备。

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分远端信标状态、发送端消息、接收端日志和接收端反馈。
2. 说明 `BEACON:SOS` 不是“报警器自己响”，而是接收端解释消息后的结果。
3. 在切换远端状态前预测发送端和接收端会出现什么日志。
4. 用表格记录 `BEACON:OK` 和 `BEACON:SOS` 两种状态的发送、接收、解释和反馈。
5. 当反馈不符合预期时，沿发送端、消息、连接、接收端、解释规则、输出反馈分段检查。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 准备两块 ESP32 DevKit 或课堂统一 ESP32 开发板，并贴上 `Beacon Sender`、`Base Receiver` 标签。
- 两块 ESP32 都使用 USB 数据线供电、上传程序和观察 Serial Monitor。
- 教师课前预接 UART 有线半成品：`Sender GPIO 17 TX2 → Receiver GPIO 16 RX2`，`Sender GND ↔ Receiver GND`。
- 默认不连接两块 ESP32 的 `5V`、`VIN` 或 `3V3`。
- 教师课前上传并验证发送端程序和接收端程序，确认两端 Serial Monitor 固定为 `9600`。
- 教师准备一张端口记录卡，标出哪个 USB 端口对应发送端，哪个对应接收端。
- 默认只使用 Serial Monitor 日志作为反馈证据。若教师希望加可见反馈，接收端 LED 必须课前接好 GPIO、电阻、方向和 GND，只做短闪。
- 准备 1-2 块备用 ESP32、每 5 组备用 1-2 根 USB 数据线、教师备用 5-10 根跳线和少量 LED / 电阻。

本节默认不接按钮、震动传感器、倾斜传感器、GPS、蜂鸣器、OLED 或无线模块。学生不现场配置无线，不更换协议，不改引脚。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 发送设备 | ESP32 DevKit，贴 `Beacon Sender` |
| 接收设备 | ESP32 DevKit，贴 `Base Receiver` |
| 开发环境 | ESP32 + Arduino IDE |
| 供电方式 | 两块 ESP32 各自通过 USB 数据线供电 |
| 设备间连接 | 教师预接 UART 有线半成品 |
| 固定速率 | USB Serial Monitor `9600`；设备间 `Serial2` 也使用 `9600` |
| 默认消息 | `BEACON:OK`、`BEACON:SOS` |
| 默认反馈 | Serial Monitor 日志；可选接收端 LED 短闪 |
| 学生可操作项 | 在教师允许时，只在发送端 Serial Monitor 输入 `OK` 或 `SOS`；观察、预测、记录、定位问题 |
| 学生不修改项 | 通信协议、消息格式、无线配置、传感器供电、TX/RX/GND 引脚、LED 引脚、接收端解释规则 |

最小连接关系：

```text
Beacon Sender GPIO 17 TX2 → Base Receiver GPIO 16 RX2
Beacon Sender GND ↔ Base Receiver GND
两块 ESP32 分别用 USB 连接课堂 PC
```

不要连接：

```text
Sender 5V / VIN / 3V3 ↔ Receiver 5V / VIN / 3V3
```

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 2 块，教师备用 1-2 块 | 发送端和接收端 |
| USB 数据线 | 每块 ESP32 1 根，每 5 组备用 1-2 根 | 供电、上传、观察日志 |
| TX/RX/GND 跳线 | 每组至少 2 根，教师备用 5-10 根 | 固定有线消息通道和共地 |
| 课堂 PC / Arduino IDE | 每组或教师演示 1 台 | 上传程序、观察两端 Serial Monitor |
| 角色标签纸 | 每组 2 张 | 标记发送端和接收端 |
| 可选 LED + 220Ω / 330Ω 电阻 | 教师预接或演示用 | 接收端 `SOS` 短反馈 |

### Dual-log Observation Protocol（双日志观察协议）

本节的证据必须同时包含发送端和接收端。Serial Monitor 是观察窗口，不是本节的“基地接收端”。

| 证据位置 | 窗口标签 | 必须看到的文字 | 说明 |
| --- | --- | --- | --- |
| Beacon Sender | `Sender Log` | `SENT:BEACON:OK` 或 `SENT:BEACON:SOS` | 说明发送端把状态写成消息并发出 |
| Base Receiver | `Receiver Log` | `RECEIVED:BEACON:OK` 或 `RECEIVED:BEACON:SOS` | 说明接收端读到了消息 |
| Base Receiver | `Receiver Log` | `action=STANDBY` 或 `action=ALERT` | 说明接收端怎样解释消息 |

如果不能同时打开两个 Serial Monitor，教师按“先 Sender Log，后 Receiver Log”的顺序展示同一轮证据。学生记录表必须同时写下 `SENT:`、`RECEIVED:` 和 `action=`。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 情境引入 | 10 分钟 | 看见远端状态可以让基地端出现不同日志 |
| 固定配置说明 | 15 分钟 | 明确两块板角色、UART 有线半成品和学生边界 |
| 观察 `BEACON:OK` | 15 分钟 | 记录发送端和接收端的基准消息证据 |
| 预测与触发 `BEACON:SOS` | 25 分钟 | 先预测，再观察接收端是否解释成 `ALERT` |
| 建模与调试 | 15 分钟 | 完成消息触发反馈链路和分段检查表 |
| 总结与小挑战 | 10 分钟 | 用自己的话说明消息如何触发接收端反馈 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`远端状态怎样通过消息触发接收端反馈？`

我们把一块 ESP32 当作远端救援信标，把另一块 ESP32 当作基地接收端。远端只有两种状态：

```text
OK：一切正常
SOS：需要报警反馈
```

发送端不会直接让基地端报警。它先把状态写成消息：

```text
BEACON:OK
BEACON:SOS
```

接收端读到消息后，再决定显示 `STANDBY` 还是 `ALERT`。

### Micro Knowledge（微知识：消息触发反馈）

它在本节课中的作用：帮助你区分“收到一串文字”和“根据文字做出反馈”。

`BEACON:SOS` 本身只是一条消息。接收端必须先读到它，再按照教师预配置的解释规则判断：如果消息等于 `BEACON:SOS`，就输出 `action=ALERT`；如果消息等于 `BEACON:OK`，就输出 `action=STANDBY`。今天不展开 UART 数据帧、无线协议、定位系统或真实救援流程。

### Task 1（任务一：认识固定消息路径）

请先指出实验台上的五个部分：

| 部分 | 今天对应什么 | 我怎么认出来 |
| --- | --- | --- |
| 远端状态 | `OK` / `SOS` |  |
| 发送端 | `Beacon Sender` ESP32 |  |
| 消息 | `BEACON:OK` / `BEACON:SOS` |  |
| 接收端 | `Base Receiver` ESP32 |  |
| 反馈 | Receiver Log 的 `action=`；可选 LED 短闪 |  |

本节不要把 USB Serial Monitor 当成“接收端”。它只是帮助人看见两块 ESP32 各自打印了什么。

### Task 2（任务二：上传或打开教师预配置程序）

发送端使用下面程序。课堂中学生只需要知道可以输入 `OK` 或 `SOS` 的位置；不修改引脚、速率、协议或消息格式。

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

HardwareSerial deviceLink(2);
String beaconState = "OK";

void readStateCommand() {
  if (!Serial.available()) {
    return;
  }

  String command = Serial.readStringUntil('\n');
  command.trim();
  command.toUpperCase();

  if (command == "OK" || command == "SOS") {
    beaconState = command;
    Serial.print("REMOTE_STATE:");
    Serial.println(beaconState);
  } else if (command.length() > 0) {
    Serial.print("IGNORED:");
    Serial.println(command);
    Serial.println("TYPE ONLY OK OR SOS");
  }
}

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
  Serial.println("Beacon Sender ready. Type OK or SOS.");
}

void loop() {
  readStateCommand();

  String message = String("BEACON:") + beaconState;

  Serial.print("SENT:");
  Serial.println(message);
  deviceLink.println(message);

  delay(1000);
}
```

接收端使用下面程序。本节不修改它。

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

HardwareSerial deviceLink(2);

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
  Serial.println("Base Receiver ready.");
}

void loop() {
  if (!deviceLink.available()) {
    return;
  }

  String incoming = deviceLink.readStringUntil('\n');
  incoming.trim();

  if (incoming.length() == 0) {
    return;
  }

  Serial.print("RECEIVED:");
  Serial.print(incoming);

  if (incoming == "BEACON:SOS") {
    Serial.println(" status=SOS action=ALERT");
  } else if (incoming == "BEACON:OK") {
    Serial.println(" status=OK action=STANDBY");
  } else {
    Serial.println(" status=UNKNOWN action=CHECK_MESSAGE");
  }
}
```

打开两端 Serial Monitor，速率都设为 `9600`。发送端窗口如果要输入命令，只输入 `OK` 或 `SOS`，不要输入 `BEACON:SOS`，也不要改成其他状态词。这里的输入只是给 `Beacon Sender` ESP32 的控制命令；它改变的是发送端程序里的 `beaconState`，Serial Monitor 仍只是控制和观察窗口，不是远端状态本身，也不是基地接收端。

### Task 3（任务三：先观察 `BEACON:OK` 消息）

先不要切换到 SOS。让发送端保持默认 `OK`，观察两端日志。

| 观察点 | 我看到什么 |
| --- | --- |
| 发送端日志是否出现 `SENT:BEACON:OK` |  |
| 接收端日志是否出现 `RECEIVED:BEACON:OK` |  |
| 接收端是否显示 `status=OK` |  |
| 接收端是否显示 `action=STANDBY` |  |
| 两端消息是否一致 |  |

如果接收端没有日志，先不要改无线、协议或引脚。本节默认没有无线，先请教师按固定图检查 UART 线和 GND。

### Task 4（任务四：先预测，再触发 `BEACON:SOS` 消息）

在发送端 Serial Monitor 输入 `SOS` 前，先写预测。

| 远端状态 | 我预测发送端日志 | 我预测接收端日志 | 我预测接收端解释 | 实际证据 |
| --- | --- | --- | --- | --- |
| `OK` | `SENT:BEACON:OK` | `RECEIVED:BEACON:OK` | `action=STANDBY` |  |
| `SOS` |  |  |  |  |
| 回到 `OK` |  |  |  |  |

操作规则：

- 只在发送端 Serial Monitor 输入 `OK` 或 `SOS`。
- 每次输入后等待 2-3 行日志稳定出现，再记录。
- 不修改接收端程序。
- 不把消息改成 `HELP`、`MOVED`、`GPS` 或其他自定义词。
- 不拔插 TX/RX/GND；如怀疑连接问题，请教师按固定图检查。

### Task 5（任务五：把消息和反馈对应起来）

完成状态解释表：

| 发送端远端状态 | 发送消息 | 接收端读到 | 接收端解释 | 默认反馈 |
| --- | --- | --- | --- | --- |
| `OK` | `BEACON:OK` |  |  | Serial Monitor 显示 `action=STANDBY` |
| `SOS` | `BEACON:SOS` |  |  | Serial Monitor 显示 `action=ALERT` |

用一句话解释：

```text
基地端出现 ALERT，不是因为它看见了真实危险，而是因为 ________。
```

### Optional Teacher Demo（可选教师演示：接收端 LED 短反馈）

如果教师课前已经把接收端 LED 接好，可以让 `BEACON:SOS` 触发 LED 短闪。这个演示只把 `action=ALERT` 变得更容易看见，不改变本节模型。

固定接法：

```text
Receiver GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极
LED 负极 → Receiver GND
```

演示边界：

- 只使用教师课前确认的 GPIO 23、电阻、LED 方向和 GND。
- 只短闪，不持续报警。
- 学生不临场接线，不改 LED 引脚。
- 如果 LED 和串口日志不一致，以 Serial Monitor 作为主证据，先检查输出链路。

教师可在接收端 `BEACON:SOS` 分支中加入短闪函数；学生本节不把 LED 代码作为必做内容。

### Model（建模）

请补完整本节链路图：

```text
Remote Beacon State ________
  ↓
Sender Message ________
  ↓
UART Wired Link ________
  ↓
Receiver Reads ________
  ↓
Receiver Interpretation ________
  ↓
Alert Feedback ________
```

也可以画成一行：

```text
Remote Beacon State → BEACON Message → Receiver Interpretation → Alert Feedback
```

再补全分段表：

| 系统部分 | 本节具体证据 | 如果不符合预期，先看什么 |
| --- | --- | --- |
| 远端状态 | `OK` / `SOS` | 是否输入了允许的状态 |
| 发送端 | `SENT:BEACON:...` | 发送端 Serial Monitor 是否有 `SENT:` |
| 消息 | `BEACON:OK` / `BEACON:SOS` | 消息是否仍是固定格式 |
| 接收端 | `RECEIVED:BEACON:...` | 接收端 Serial Monitor 是否有 `RECEIVED:` |
| 解释规则 | `action=STANDBY` / `action=ALERT` | 接收端是否把 `SOS` 解释成 `ALERT` |
| 输出反馈 | 串口日志；可选 LED 短闪 | LED 若不亮，先以串口判断，再查 LED 链路 |

### Debug（调试）

如果没有看到预期反馈，不直接说“救援系统坏了”。按下面顺序检查：

```text
远端状态 → 发送端日志 → 消息文本 → UART/GND 连接 → 接收端日志 → 接收端解释 → 输出反馈
```

| 检查点 | 学生先看什么 | 何时请教师确认 |
| --- | --- | --- |
| 远端状态 | 是否只输入 `OK` 或 `SOS` | 如果发送端显示 `IGNORED:` |
| 发送端日志 | 是否出现 `SENT:BEACON:OK` 或 `SENT:BEACON:SOS` | 如果发送端无日志或上传失败 |
| 消息文本 | 是否仍是 `BEACON:` 加 `OK` / `SOS` | 如果出现其他词或大小写不一致 |
| 设备间连接 | 不自行拔插，只检查角色标签是否清楚、线是否明显松动 | 请教师按 TX/RX/GND 固定图检查 |
| 接收端日志 | 是否出现 `RECEIVED:` | 如果接收端窗口空白或端口不确定 |
| 接收端解释 | `BEACON:SOS` 是否对应 `action=ALERT` | 如果收到消息但解释不对 |
| 输出反馈 | 可选 LED 是否短闪，串口是否已有 `ALERT` | 如果串口对但 LED 不亮，请教师查 GPIO 23、电阻、LED 方向和 GND |

不要通过改无线配置、换协议、接传感器或试新引脚来“修复”本节问题。本节只定位固定链路中的哪一段没有按预期工作。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 请同伴只看接收端日志，判断远端当前是 `OK` 还是 `SOS`。
2. 在纸上画出“如果接收端没有 `ALERT`，可能是哪一段出了问题”。
3. 让发送端从 `SOS` 回到 `OK`，预测接收端是否还应该显示 `action=ALERT`。

挑战只围绕 `BEACON:OK` / `BEACON:SOS` 两种消息，不新增第三种状态、不改协议、不接传感器、不启用无线。

### Summary（总结）

请用自己的话完成三句话：

- 本节的远端状态只有：____。
- 接收端知道远端状态，是因为它收到了：____。
- 接收端出现 `ALERT`，是因为：____。

最后再看一遍本节模型：

```text
Remote Beacon State → BEACON Message → Receiver Interpretation → Alert Feedback
```

今天不是为了做真实救援设备。今天只看见一个通信系统里的关键关系：远端状态可以写成消息，另一端读到并解释这条消息后，才产生反馈。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出哪块 ESP32 是发送端，哪块是接收端。
- 学生能说明 Serial Monitor 是观察工具，不是基地端本身。
- 学生能同时记录 `SENT:`、`RECEIVED:` 和 `action=` 三类证据。
- 学生能在输入 `SOS` 前预测 `BEACON:SOS` 和 `action=ALERT`。
- 学生能解释 `BEACON:OK` 对应 `STANDBY`，`BEACON:SOS` 对应 `ALERT`。
- 学生能画出 `Remote Beacon State → BEACON Message → Receiver Interpretation → Alert Feedback`。
- 学生遇到异常时能沿发送、消息、接收、解释、输出分段检查。

## What Not To Teach（不教学内容）

本节不讲：

- 真实救援系统、急救流程、公共安全部署或产品化报警器。
- 震动传感器、倾斜传感器、按钮、GPS、云服务、手机 App 或第三块设备。
- 无线、ESP-NOW、Wi-Fi、蓝牙、配网、路由器或公网通信。
- 完整 UART 原理、数据帧、校验位、缓冲区、可靠传输或重试机制。
- 学生自定义协议、增加消息类型、修改接收端解释规则或更换引脚。
- 蜂鸣器、持续报警、音量设计、真实定位或地图显示。
