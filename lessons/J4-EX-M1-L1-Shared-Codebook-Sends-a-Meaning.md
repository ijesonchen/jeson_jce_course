# J4-EX-M1-L1 Shared Codebook Sends a Meaning（共享码本发送含义）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 双方怎样用同一张码本把短消息解释成同一个意思 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 共享码本 / 消息约定决定接收端怎样解释短消息 |
| 主要产出 | 4 条短消息码本、预测记录、发送 / 接收 / 解释日志表 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

本节是 `J4-EX-M1 Secret Emoji Messenger` 的首节探索课。它复用 J4-M2 的两块 ESP32 有线半成品通信路径，但不把重点放在 UART、无线或协议比较上。学生只关注一件事：发送端和接收端必须共享同一张码本，接收端才会把短消息解释成同一个意思。

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分短消息本身和接收端解释出来的含义。
2. 说明 `EMOJI:HAPPY` 这类文本不会自动带有含义，含义来自双方共享的码本。
3. 在发送 4 条短消息前，预测接收端日志会显示哪条消息和哪种解释。
4. 用表格表达 `Shared Codebook → Message → Receiver Interpretation`。
5. 当解释不符合预期时，先检查共享码本、发送日志、接收日志和解释表，不改通信协议、供电方式或引脚。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 准备两块 ESP32 DevKit 或课堂统一 ESP32 开发板，并贴上 `Sender`、`Receiver` 标签。
- 教师课前上传发送端和接收端程序，确认两块 ESP32 都能通过 USB 独立供电并打印日志。
- 教师预接或半成品固定 TX/RX 交叉线和 GND：`Sender TX2 GPIO 17 → Receiver RX2 GPIO 16`，`Receiver TX2 GPIO 17 → Sender RX2 GPIO 16`，`Sender GND ↔ Receiver GND`。
- 默认不连接两块板的 `5V`、`VIN` 或 `3V3`，两块 ESP32 分别由 USB 供电。
- 确认 Arduino IDE 的 Board / Port 可用，Serial Monitor 使用 `9600`。
- 准备一张共享码本卡，默认包含 4 条短消息：`EMOJI:HAPPY`、`EMOJI:SAD`、`EMOJI:HELP`、`EMOJI:WIN`。
- 准备 1–2 块备用 ESP32、每 5 组备用 1–2 根 USB 数据线、教师备用 5–10 根公对母或公对公跳线。
- 本节不新增矩阵键盘、OLED、蜂鸣器、LED、按钮、传感器、网页、无线、云服务或 Raspberry Pi。
- 课堂 PC 只作为 Arduino IDE 上传和 Serial Monitor 观察工具，不作为学生需要建模的通用计算设备。

### Fixed Experiment Setup（固定实验配置）

本节使用两块 ESP32 的 UART 有线半成品消息路径。学生主要选择或修改 4 条短消息，预测接收端解释，并观察两端日志。

| 项目 | 固定选择 |
| --- | --- |
| 发送设备 | ESP32 DevKit，贴 `Sender` |
| 接收设备 | ESP32 DevKit，贴 `Receiver` |
| 开发环境 | ESP32 + Arduino IDE |
| 供电方式 | 两块 ESP32 各自通过 USB 数据线供电 |
| 设备间连接 | 教师预接 TX/RX 交叉线和 GND |
| 固定速率 | USB Serial Monitor `9600`；设备间 `Serial2` 也使用 `9600` |
| 默认消息格式 | `EMOJI:VALUE` |
| 默认码本大小 | 4 条短消息 |
| 观察证据 | 发送端 Serial Monitor 和接收端 Serial Monitor |
| 学生修改边界 | 默认只改发送端 `chosenIndex`，按顺序测试 4 条消息；如教师安排码本修改，只改共享码本中的 4 条短消息和解释文字 |
| 不修改 | 通信协议、`rxPin`、`txPin`、串口速率、供电方式、TX/RX/GND 接线、接收端通信代码 |

最小连接关系：

```mermaid
flowchart LR
  S[Sender ESP32] -- UART wired message --> R[Receiver ESP32]
  S -- USB log --> PS[Sender Serial Monitor]
  R -- USB log --> PR[Receiver Serial Monitor]
  C[Shared Codebook] --> S
  C --> R
```

教师预接线说明：

| 连接 | 固定引脚 | 说明 |
| --- | --- | --- |
| Sender 发送到 Receiver | Sender `GPIO 17 TX2` → Receiver `GPIO 16 RX2` | Receiver 读取 Sender 发出的消息 |
| Receiver 发送到 Sender | Receiver `GPIO 17 TX2` → Sender `GPIO 16 RX2` | 可保留为半成品交叉线，本节不作为学生观察重点 |
| 共地 | Sender `GND` ↔ Receiver `GND` | 两块板需要共同参考地 |
| 禁止连接 | `5V` / `VIN` / `3V3` | 不连接两块板的电源脚 |

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 2 块，教师备用 1–2 块 | 发送端和接收端 |
| USB 数据线 | 每块 ESP32 1 根，每 5 组备用 1–2 根 | 供电、上传、观察日志 |
| TX/RX/GND 跳线 | 每组 3 根，教师备用 5–10 根 | 两块 ESP32 之间的有线消息通道 |
| 课堂 PC / Arduino IDE | 每组或教师演示 1 台 | 上传程序、观察 Serial Monitor |
| 共享码本卡 | 每组 1 张 | 记录 4 条短消息和对应含义 |
| 角色标签纸 | 每组 2 张 | 标记发送端和接收端，减少混淆 |

### Safety and Classroom Management（安全与课堂管理）

- 两块 ESP32 只使用 USB 供电，不使用外部电源、电池盒或电源模块。
- 学生不连接或断开 `5V`、`VIN`、`3V3`。
- 学生不自行更换 TX/RX 引脚、串口速率或设备间连接方式。
- 教师必须安排一次“双日志观察”：优先使用两个已标记的 Serial Monitor 窗口同时显示 `Sender Log` 和 `Receiver Log`；如果设备或电脑限制不能同时显示，教师用投屏或切换端口按顺序展示同一轮的发送端和接收端日志。
- 每次只改变共享码本相关内容：选择哪一条消息，或在教师许可下修改 4 条短消息及对应含义。
- 不把本节扩展成 ESP-NOW、Wi-Fi、蓝牙、Web、App、云服务或通信协议比较。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 情境引入 | 10 分钟 | 看见同一条短消息需要共同约定才有意义 |
| 固定配置确认 | 15 分钟 | 标出发送端、接收端、共享码本和两端日志 |
| 观察默认码本 | 15 分钟 | 发送 1 条基准消息，确认接收端解释来自码本 |
| 预测与 4 条消息实验 | 25 分钟 | 依次选择 4 条短消息，预测并记录接收端解释 |
| 建模与调试 | 15 分钟 | 完成共享码本模型和分段检查表 |
| 总结与小挑战 | 10 分钟 | 用自己的话说明共享码本为什么重要 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`双方怎样用同一张码本把短消息解释成同一个意思？`

一条消息像 `EMOJI:HAPPY`，本身只是文本。它表示“开心”“任务完成”还是“请来帮忙”，取决于发送端和接收端有没有使用同一张码本。今天只观察这条链路：

```text
Shared Codebook → Sender Message → Receiver Lookup → Meaning Log
```

### Micro Knowledge（微知识：共享码本）

共享码本是一张双方都同意使用的表。表里写着每条短消息代表什么含义。发送端发出短消息，接收端收到短消息后查同一张表，再打印解释。

本节的重点不是“表情符号很有趣”，也不是“串口通信怎样工作”。重点是：同一条文本只有放进共同约定里，接收方才知道该怎样解释。

本节不展开：加密、密码学、完整通信协议、UART 数据帧、无线配对、网络配置、自动纠错或消息安全。

### Task 1（任务一：认识共享码本）

先看默认码本。每一行都有一条短消息和一个约定含义：

| 码本编号 | 短消息 | 约定含义 |
| --- | --- | --- |
| 0 | `EMOJI:HAPPY` | 我很开心 |
| 1 | `EMOJI:SAD` | 我有点难过 |
| 2 | `EMOJI:HELP` | 我需要帮助 |
| 3 | `EMOJI:WIN` | 我们完成挑战 |

请先回答：

| 问题 | 我的回答 |
| --- | --- |
| 发送端会发出哪一类文本 |  |
| 接收端怎样知道这条文本的含义 |  |
| 如果接收端没有这张码本，它还能确定含义吗 |  |
| 本节真正要改变的变量是什么 |  |

不要把 `HAPPY` 直接当成机器“理解了开心”。机器只是按表查到对应解释。

### Task 2（任务二：观察一条基准消息）

发送端使用这段程序。教师可以课前上传，学生只需要看懂 `messageBook` 和 `chosenIndex`。

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

HardwareSerial deviceLink(2);

const char* messageBook[4] = {
  "EMOJI:HAPPY",
  "EMOJI:SAD",
  "EMOJI:HELP",
  "EMOJI:WIN"
};

int chosenIndex = 0;

void setup() {
  Serial.begin(9600);
  deviceLink.begin(9600, SERIAL_8N1, rxPin, txPin);
}

void loop() {
  const char* messageText = messageBook[chosenIndex];

  Serial.print("SENT:");
  Serial.println(messageText);

  deviceLink.println(messageText);
  delay(1500);
}
```

接收端使用这段程序。本节不修改通信部分；如果教师安排码本修改，只修改 `codeBook` 和 `meaningBook` 的 4 行内容。

```cpp
#include <HardwareSerial.h>

const int rxPin = 16;
const int txPin = 17;

HardwareSerial deviceLink(2);

const char* codeBook[4] = {
  "EMOJI:HAPPY",
  "EMOJI:SAD",
  "EMOJI:HELP",
  "EMOJI:WIN"
};

const char* meaningBook[4] = {
  "MEANING:I am happy",
  "MEANING:I feel sad",
  "MEANING:I need help",
  "MEANING:We finished the challenge"
};

String explainMessage(String incoming) {
  for (int i = 0; i < 4; i++) {
    if (incoming == codeBook[i]) {
      return String(meaningBook[i]);
    }
  }

  return "MEANING:UNKNOWN_CODE";
}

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
    Serial.println(explainMessage(incoming));
  }
}
```

打开两个 Serial Monitor，确认速率都是 `9600`。基准消息应出现类似日志：

```text
Sender Log:
SENT:EMOJI:HAPPY

Receiver Log:
RECEIVED:EMOJI:HAPPY
MEANING:I am happy
```

观察时填写：

| 观察点 | 我看到什么 |
| --- | --- |
| 发送端日志是否出现 `SENT:EMOJI:HAPPY` |  |
| 接收端日志是否出现 `RECEIVED:EMOJI:HAPPY` |  |
| 接收端解释是否是 `MEANING:I am happy` |  |
| 这条解释来自消息本身，还是来自共享码本 |  |

### Task 3（任务三：先预测，再选择 4 条短消息）

本节默认只修改发送端这一行：

```cpp
int chosenIndex = 0;
```

把 `chosenIndex` 依次改成 `0`、`1`、`2`、`3`。每次改动前先预测，再 Upload 到发送端，然后观察两端日志。

| `chosenIndex` | 我预测发送消息 | 我预测接收端解释 | 实际 `SENT:` | 实际 `RECEIVED:` / `MEANING:` | 是否符合共享码本 |
| --- | --- | --- | --- | --- | --- |
| 0 |  |  |  |  |  |
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |

修改规则：

- 只改 `chosenIndex` 后面的数字。
- 只能使用 `0`、`1`、`2`、`3`。
- 改完后只上传到发送端。
- 不改 `rxPin`、`txPin`、`Serial.begin(9600);` 或 `deviceLink.begin(...)`。
- 不拔插 TX/RX/GND 跳线；如怀疑连接问题，请教师按固定图检查。

如果发送端和接收端日志都显示同一条消息，但接收端解释和你预测不同，先回到共享码本查对应行。

### Task 4（任务四：设计或修改一张 4 行码本）

这是可选任务，不进入默认必做流程；如果时间不足，直接跳到建模。若课堂进度允许，教师可以让每组先在纸上设计一张新的 4 行码本。仍然保持 `TYPE:VALUE` 形式，仍然只有 4 条短消息。

| 码本编号 | 我们设计的短消息 | 我们约定的含义 | 接收方看到后应怎样解释 |
| --- | --- | --- | --- |
| 0 |  |  |  |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |

设计边界：

- 短消息要短，例如 `MOOD:HAPPY`、`TEAM:HELP`、`GAME:WIN`。
- 每条消息只表达一个含义。
- 不新增第 5 条消息。
- 不把一条消息写成完整句子。
- 不改设备连接、串口速率、通信代码、供电方式或引脚。
- 默认只做纸面设计，不要求每组上传新码本。
- 如果教师安排上板验证，一次只改一行、只改一个位置：先改发送端一条 `messageBook` 并预测接收端会出现 `MEANING:UNKNOWN_CODE`；教师确认后，再同步修改接收端 `codeBook` 和 `meaningBook`。

本节的修改仍然只是共享码本，不是更换通信协议。

### Model（建模）

请把今天的模型写成一张表：

| 系统部分 | 本节发生了什么 |
| --- | --- |
| Shared Codebook | 双方同意 4 条短消息分别代表什么 |
| Sender Message | 发送端按编号发出一条短消息 |
| Communication Channel | 教师预配置的 ESP32 UART 有线半成品路径传送文本 |
| Receiver Lookup | 接收端把收到的文本拿去查同一张码本 |
| Meaning Log | Serial Monitor 打印 `MEANING:...` 作为观察证据 |

再画出一条简化链路：

```text
Shared Codebook → Message → Receiver Interpretation
```

本节的重点不是“ESP32 会聊天”，而是看见：消息含义来自发送方和接收方的共同约定。

### Debug（调试）

如果接收端解释没有按预测出现，不直接说“通信坏了”。按下面顺序检查：

```text
共享码本 → 发送端选择 → 发送端日志 → 接收端日志 → 接收端解释
```

| 检查点 | 学生先看什么 | 何时请教师确认 |
| --- | --- | --- |
| 共享码本 | 4 条短消息和含义是否写清楚，两端是否使用同一张表 | 如果发送端和接收端码本不一致 |
| 发送端选择 | `chosenIndex` 是否是 `0`、`1`、`2`、`3` 之一 | 不需要 |
| 发送端日志 | 是否出现 `SENT:...`，消息是否是预测的那一条 | 如果发送端没有日志或上传失败 |
| 接收端日志 | 是否出现 `RECEIVED:...`，是否和 `SENT:` 一致 | 如果窗口空白或端口不确定 |
| 接收端解释 | `MEANING:` 是否和码本对应行一致 | 如果出现 `MEANING:UNKNOWN_CODE` |
| 设备连接 | 不自行拔插，只看角色标签和固定线是否明显松动 | 请教师按 TX/RX/GND 固定图检查 |

不要用“换成无线”“换一个引脚”“重新配网”解决本节问题。今天的问题只沿共享码本、消息选择、发送日志、接收日志和解释表检查。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 让同伴只看接收端 `RECEIVED:` 和 `MEANING:`，判断发送端选择了哪个 `chosenIndex`。
2. 把 `EMOJI:HELP` 的含义改成“请老师过来”，并说明发送端和接收端哪两处码本必须保持一致。
3. 设计一张新码本，让另一组先预测 4 条消息的解释，再观察日志验证。

挑战仍然只围绕共享码本和消息约定，不新增矩阵键盘、OLED、蜂鸣器、LED、网页、无线、云服务或第三块设备。

### Teacher Fallback or Extension Notes（教师 fallback 或扩展说明）

如果教师因课堂布线条件改用 ESP-NOW 或其他已经验证的无线样例，本节学生任务不变：仍然只处理 4 条短消息和共享码本。无线只替代教师预配置的通信通道，不进入学生默认任务，不比较协议，不配网。

默认学生材料仍以两块 ESP32 + USB 供电 + Serial Monitor + 教师预配置 UART 有线半成品消息为准。

### Summary（总结）

请用自己的话完成三句话：

- 本节的共享码本是：____。
- 接收端能解释消息，是因为：____。
- 如果同一条消息在两端码本中含义不同，可能发生：____。

最后再看一遍本节模型：

```text
Shared Codebook → Sender Message → Receiver Lookup → Meaning Log
```

今天不是为了学习某个通信协议，也不是为了做真正安全的加密通信。今天只看见一件事：发送端和接收端共享同一张码本时，一条短消息才会变成双方都能理解的含义。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出发送端、接收端、短消息、共享码本和 Serial Monitor 观察窗口。
- 学生能说明短消息的含义来自共享码本，不是文本自动带来的。
- 学生能在发送前预测 4 条短消息的接收端解释。
- 学生能记录同一轮消息的 `SENT:`、`RECEIVED:` 和 `MEANING:` 证据。
- 学生能完成 4 行共享码本表。
- 学生遇到解释异常时能先检查码本一致性、发送日志和接收日志，而不是改协议、供电或引脚。

## What Not To Teach（不教学内容）

本节不讲：

- UART 数据帧、波特率计算、缓冲区、校验位或完整 Serial API。
- Wi-Fi、ESP-NOW、蓝牙、HTTP、MQTT、网页、手机 App、云服务或网络配置。
- 矩阵键盘、OLED、蜂鸣器、LED、按钮、传感器或新输出器件。
- 真实加密、密码学、安全通信或身份认证。
- 多设备广播、寻址、重试、握手或可靠传输机制。
- PC 作为通用计算设备的系统模型、Raspberry Pi、数据库或复杂 UI。
