# J5-M3-L2 Design a Status Message（设计状态消息）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 怎样设计一条让观察端读得懂的状态消息 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 状态消息的字段如何影响观察端解释 |
| 主要产出 | 消息格式表、字段作用说明、一次消息标签预测记录 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分原始输入、状态标签和更新编号三个消息字段。
2. 解释观察端不是只需要看到文字，还需要知道每个字段是什么意思。
3. 在修改状态标签前，预测 Serial Monitor 中哪一段文字会变化。
4. 用消息格式表表达 `count`、`raw`、`status` 的作用。
5. 当观察端误解状态时，先检查字段含义和格式，而不是新增网页或无线功能。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M3-L1` 的一块 ESP32 + 一个已验证按钮 / 开关输入 + Serial Monitor 观察端。
- 教师提前确认 GPIO 27、`INPUT_PULLUP`、USB 数据线、Board / Port 和 Serial Monitor `9600` 都可用。
- 教师固定本节输入语言，默认“按下 / 触发侧”为 `ACTIVE`，“松开 / 正常侧”为 `IDLE`。
- 准备一套可工作的结构化状态消息程序，能持续打印 `count=... raw=... status=...`。
- 准备备用按钮或开关、跳线、USB 数据线和 1-2 块备用 ESP32。
- 本节不改变输入接法，不新增 LED、蜂鸣器、第二块 ESP32、网页、Wi-Fi、云服务或 Raspberry Pi。

课堂 PC 只用于 Arduino IDE 上传和 Serial Monitor 观察。学生要建模的是消息字段，不是 PC 操作系统、网页界面或网络服务。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 面包板按钮或教师固定的开关 |
| 输入引脚 | GPIO 27 |
| 输入接法 | GPIO 27 → 按钮 / 开关 → GND，程序使用 `INPUT_PULLUP` |
| 观察端 | Arduino IDE Serial Monitor |
| 串口速率 | `9600` |
| 消息字段 | `count`、`raw`、`status` |
| 学生修改边界 | 只修改 `activeStatusText` / `idleStatusText` 的文字，不改引脚、接线或字段名 |

固定消息格式：

```text
count=数字 raw=PRESSED/RELEASED status=ACTIVE/IDLE
```

字段含义：

| 字段 | 作用 |
| --- | --- |
| `count` | 说明这是第几条更新，帮助观察端判断消息是否还在变新 |
| `raw` | 说明 ESP32 直接读到的输入状态 |
| `status` | 说明给人看的状态标签 |

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 按钮 / 开关结构化消息系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 读取输入并发送状态消息 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| Breadboard | 每组 1 块 | 固定输入连接 |
| 按钮 / 开关 | 每组 1 个，教师备用 2-4 个 | 产生本地输入状态 |
| 跳线 | 每组 3-5 根，每班备用 10-20 根 | 连接输入和 GND |
| 消息格式记录表 | 每名学生 1 张 | 记录字段、含义和观察结果 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复现 L1 观察端链路 | 10 分钟 | 确认输入变化能出现在 Serial Monitor |
| 引入消息字段 | 15 分钟 | 区分 `count`、`raw` 和 `status` |
| 上传结构化状态消息程序 | 20 分钟 | 看见同一条消息中不同字段承担不同作用 |
| 修改状态标签 | 25 分钟 | 只改变给人看的标签，观察原始输入不变 |
| 建模与调试 | 10 分钟 | 完成消息格式表和格式检查 |
| 总结与小挑战 | 10 分钟 | 用字段解释观察端怎样读懂状态 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`怎样设计一条让观察端读得懂的状态消息？`

上一节只要能看到 `local_input=PRESSED` 或 `local_input=RELEASED`，就知道输入已经被传到观察端。今天我们要让消息更清楚：它是哪一次更新，ESP32 原始读到了什么，给人看的状态标签是什么。

### Micro Knowledge（微知识：消息格式是约定）

消息格式像一张固定格式的小纸条。发送者和观察者都知道 `raw` 表示原始输入，`status` 表示给人看的状态标签，`count` 表示第几条更新。如果字段名字乱变，观察端的人就要猜这段文字是什么意思。通信和监控系统最先需要的不是复杂技术，而是双方能稳定理解的约定。

本节不展开：JSON、HTTP、数据库字段、网页前端、协议栈或生产级日志格式。

### Task 1（任务一：比较普通消息和字段消息）

先看两种消息：

```text
local_input=PRESSED observer_status=ACTIVE
```

```text
count=12 raw=PRESSED status=ACTIVE
```

填写比较表：

| 问题 | 普通消息能回答吗 | 字段消息能回答吗 |
| --- | --- | --- |
| ESP32 当前读到按下还是松开 |  |  |
| 观察端给人的状态标签是什么 |  |  |
| 这条消息是否比上一条更新 |  |  |

本节不要求使用更复杂格式。我们只要把三个字段的意义说清楚。

### Task 2（任务二：上传结构化状态消息程序）

重点看这三段：

- `messageCount` 每发一条消息加 1。
- `raw` 来自 ESP32 对 GPIO 27 的读取。
- `status` 是给观察端的人看的标签。

```cpp
const int inputPin = 27;

unsigned long messageCount = 0;

const char* activeStatusText = "ACTIVE";
const char* idleStatusText = "IDLE";

void setup() {
  Serial.begin(9600);
  pinMode(inputPin, INPUT_PULLUP);
}

void loop() {
  int inputState = digitalRead(inputPin);
  bool activeNow = (inputState == LOW);

  messageCount++;

  Serial.print("count=");
  Serial.print(messageCount);

  Serial.print(" raw=");
  if (activeNow) {
    Serial.print("PRESSED");
  } else {
    Serial.print("RELEASED");
  }

  Serial.print(" status=");
  if (activeNow) {
    Serial.println(activeStatusText);
  } else {
    Serial.println(idleStatusText);
  }

  delay(1000);
}
```

上传后打开 Serial Monitor，确认速率是 `9600`。先观察 5 条消息，看看 `count` 是否每秒增加。

### Task 3（任务三：记录字段变化）

每次改变输入前先预测。注意不是所有字段都会变。

| 输入动作 | 我预测 `count` | 我预测 `raw` | 我预测 `status` | 实际观察端证据 |
| --- | --- | --- | --- | --- |
| 保持松开 / 正常侧 | 增加 / 不变 |  |  |  |
| 按下 / 触发侧 | 增加 / 不变 |  |  |  |
| 保持按下 3 秒 | 增加 / 不变 |  |  |  |
| 再次松开 / 正常侧 | 增加 / 不变 |  |  |  |

讨论：

- 为什么不改变输入时，`count` 仍然会增加？
- 为什么 `raw` 和 `status` 通常一起改变？
- 如果 `count` 不再增加，观察端还能不能确定自己看到的是新状态？

最后一个问题只做概念铺垫，会在 L3 用默认故障卡专门处理。本节不要求学生诊断或修复过期观察端。

### Task 4（任务四：只修改状态标签）

现在只改变给人看的状态标签。把这两行：

```cpp
const char* activeStatusText = "ACTIVE";
const char* idleStatusText = "IDLE";
```

改成：

```cpp
const char* activeStatusText = "CHECK";
const char* idleStatusText = "OK";
```

修改前先预测：`raw` 会不会改变？`status` 会不会改变？

| 版本 | 输入动作 | 我预测 `raw` | 我预测 `status` | 实际证据 |
| --- | --- | --- | --- | --- |
| `ACTIVE` / `IDLE` | 按下 / 松开 |  |  |  |
| `CHECK` / `OK` | 按下 / 松开 |  |  |  |

修改规则：

- 只改 `activeStatusText` 和 `idleStatusText` 双引号里的文字。
- 不改 `raw` 字段名。
- 不改 `count`。
- 不改 GPIO、按钮 / 开关接线、Serial Monitor 速率或观察端。

这样做是为了看清：本地输入没有变，原始读数没有变，给人的状态标签变了，观察端解释就会变。

### Model（建模：消息格式表）

请完成本节消息格式表：

| 字段 | 可能取值 | 来自哪里 | 观察端怎样使用 |
| --- | --- | --- | --- |
| `count` |  |  |  |
| `raw` |  |  |  |
| `status` |  |  |  |

再用一行图表达：

```text
ESP32 Read → raw field → status rule → Serial Message → Observer Interpretation
```

用自己的话完成一句：

```text
观察端读懂状态，不只是因为有文字，还因为每个字段都有 ________。
```

### Debug（调试）

如果观察端误解状态，按下面顺序检查：

```text
字段名 → 原始输入字段 → 状态标签字段 → 更新编号 → 人的解释
```

| 现象 | 可能在哪一段 | 先检查什么 |
| --- | --- | --- |
| `raw` 随按钮变化，但 `status` 标签让人看不懂 | 状态标签 | `activeStatusText` / `idleStatusText` 是否清楚 |
| `status` 显示正确，但不知道是不是新消息 | 更新编号 | `count` 是否持续增加 |
| 字段名一会儿叫 `status`，一会儿叫 `state` | 字段约定 | 字段名是否保持固定 |
| Serial Monitor 文字乱码或没有新行 | 观察端设置 | 速率是否 `9600`，端口是否正确 |

不要用新增网页、无线或云服务来解决字段不清楚的问题。字段不清楚时，先修消息格式。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 设计一组更适合本班故事的 `status` 标签，但保持字段名不变。
2. 删除纸面消息里的 `raw` 字段，说明观察端会少知道什么。本节不要求改代码删除字段。
3. 让同伴只看一条消息，判断它是否包含“原始输入”“给人看的状态”和“更新编号”。

挑战只改变消息设计，不新增网页、Wi-Fi、云服务、第二块 ESP32、显示屏或 Raspberry Pi。

### Summary（总结）

请用自己的话完成三句话：

- `raw` 字段表示：____。
- `status` 字段表示：____。
- `count` 字段能帮助观察端判断：____。

最后再看一遍本节模型：

```text
Local Input → ESP32 Read → Message Fields → Serial Monitor → Human Interpretation
```

今天不是为了学习复杂协议，而是看见状态消息需要稳定字段。字段清楚，观察端才更容易判断系统现在是什么状态。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能说出 `count`、`raw`、`status` 三个字段的作用。
- 学生能在修改状态标签前预测哪些字段会变、哪些字段不会变。
- 学生能完成消息格式表。
- 学生能解释消息字段影响观察端解释，而不是改变本地输入本身。
- 学生能说明 `count` 是更新编号，并知道“如果 `count` 不更新，需要到 L3 的过期观察端调试方法处理”。
- 学生遇到状态误解时能先检查字段名、原始输入、状态标签和更新编号。

## What Not To Teach（不教学内容）

本节不讲：

- JSON、HTTP、MQTT、网页状态页、浏览器或前端界面。
- Wi-Fi 配网、无线通信、本地 AP、云服务、数据库或账号系统。
- 第二块 ESP32、多设备通信或生产级日志系统。
- Raspberry Pi、Linux、PC 通用计算设备模型或本地服务。
- 串口底层协议、缓冲区、完整 C++ 字符串处理或复杂解析器。
