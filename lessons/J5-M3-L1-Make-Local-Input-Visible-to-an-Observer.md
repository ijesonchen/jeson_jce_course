# J5-M3-L1 Make Local Input Visible to an Observer（让本地输入对观察端可见）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 本地按钮 / 开关状态怎样让电脑观察端看见 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 本地输入被表达成 Serial Monitor 中的一条状态消息 |
| 主要产出 | 信息链路图、输入 / 消息 / 观察端记录表、一次预测说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出本地输入、ESP32 读取、串口状态消息和观察端显示分别是什么。
2. 解释 Serial Monitor 看到的是 ESP32 发出的消息，不是按钮本身。
3. 在按下或松开按钮 / 开关前，预测观察端会出现哪条状态消息。
4. 只改变本地输入，记录 Serial Monitor 中状态消息是否同步变化。
5. 画出 `Button / Switch Input → ESP32 Read → Serial Message → Serial Monitor → Human Observation`。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M3 Connected Monitor` 的默认路径：一块 ESP32、一个已验证按钮 / 开关输入、课堂 PC 上的 Serial Monitor。
- 教师准备一套可工作的 ESP32 + 按钮 / 开关示例系统，并确认 Serial Monitor 能稳定显示状态消息。
- 默认使用教师预搭建或半成品输入电路；学生先观察本地输入和观察端状态，不重新探索多种接法。
- 教师提前确认按钮 / 开关接法、GPIO 27、GND、USB 数据线、Board / Port 和 Serial Monitor 波特率 `9600`。
- 教师固定一种课堂语言，例如“按下 / 触发侧表示本地输入 ACTIVE”，“松开 / 正常侧表示本地输入 IDLE”。
- 准备备用按钮或开关、跳线、USB 数据线和 1-2 块备用 ESP32。
- 本节不使用网页状态页、Wi-Fi 配网、云服务、数据库、第二块 ESP32 或 Raspberry Pi。

本节没有本地 LED 输出。观察端只使用 Serial Monitor，课堂 PC 只用于上传程序和观察串口消息，不作为学生需要建模的通用计算设备。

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
| 观察消息 | `local_input=... observer_status=...` |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察 |

本节把 Serial Monitor 称为“观察端”，意思是它不在按钮电路上，而是在电脑窗口里显示 ESP32 发出的状态消息。这里没有网络远程访问，也没有浏览器页面。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 按钮 / 开关状态消息系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 读取输入并发送串口状态消息 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| Breadboard | 每组 1 块 | 固定输入连接 |
| 按钮 / 开关 | 每组 1 个，教师备用 2-4 个 | 产生本地输入状态 |
| 跳线 | 每组 3-5 根，每班备用 10-20 根 | 连接输入和 GND |
| 课堂 PC / Arduino IDE | 每组或教师演示 1 台 | 上传程序、打开 Serial Monitor |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看到按钮在本地，状态出现在电脑观察窗口 |
| 固定输入与观察端确认 | 15 分钟 | 明确 GPIO 27、`INPUT_PULLUP`、Serial Monitor 和 `9600` |
| 上传基准状态消息程序 | 20 分钟 | 看见本地输入被表达成串口状态消息 |
| 预测与观察 | 25 分钟 | 只改变按钮 / 开关输入，记录观察端变化 |
| 建模与调试 | 10 分钟 | 完成信息链路图和分段检查 |
| 总结与小挑战 | 10 分钟 | 用消息解释“观察端看到的状态从哪里来” |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`本地按钮 / 开关状态怎样让观察端看见？`

如果人不盯着按钮电路，只看电脑上的 Serial Monitor，能不能知道按钮当前是什么状态？今天我们只做一件事：让 ESP32 把本地输入读到的状态，变成一条观察端能看到的状态消息。

### Micro Knowledge（微知识：观察端看到的是消息）

Serial Monitor 不是直接看见按钮。它看到的是 ESP32 通过 USB 串口发出来的文字消息。按钮状态先进入 ESP32，ESP32 按约定写成 `local_input=PRESSED` 或 `local_input=RELEASED`，观察端才显示出来。观察端显示可信不可信，取决于输入读取和消息表达是否正确。

本节不展开：网页、Wi-Fi、HTTP、云服务、数据库、串口底层协议或生产监控系统。

### Task 1（任务一：标出本地输入和观察端）

本节固定信息链路：

```text
Button / Switch Input → ESP32 GPIO 27 → Serial Message → Serial Monitor → Human Observation
```

请先填写角色表：

| 系统部分 | 本节具体对象 | 角色 |
| --- | --- | --- |
| Local Input | 按钮 / 开关，GPIO 27 |  |
| Collector | ESP32 程序读取 `digitalRead(27)` |  |
| Message | 串口状态文字 |  |
| Observer Display | Serial Monitor |  |
| Human Feedback | 人根据观察端判断当前状态 |  |

接线或改线前先断开 USB。看不清 GPIO 或 GND 时，不按线的颜色猜，先请教师确认。

### Input and Observer Checklist（输入与观察端检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开，教师确认后再连接 USB |
| 按钮 / 开关一侧接 GPIO 27，另一侧接 GND |
| 程序使用 `pinMode(inputPin, INPUT_PULLUP)` |
| 按下通常读到 `LOW`，松开通常读到 `HIGH` |
| Arduino IDE 选择了正确 Board / Port |
| Serial Monitor 速率是 `9600` |
| 本节只改变本地输入，不改网页、Wi-Fi、云端或第二块设备 |

### Task 2（任务二：上传基准状态消息程序）

重点观察两件事：

- `local_input` 表示 ESP32 当前读到的本地输入。
- `observer_status` 是写给观察端的人读的状态标签。

```cpp
const int inputPin = 27;

void setup() {
  Serial.begin(9600);
  pinMode(inputPin, INPUT_PULLUP);
}

void loop() {
  int inputState = digitalRead(inputPin);

  if (inputState == LOW) {
    Serial.println("local_input=PRESSED observer_status=ACTIVE");
  } else {
    Serial.println("local_input=RELEASED observer_status=IDLE");
  }

  delay(500);
}
```

上传后打开 Serial Monitor，确认速率是 `9600`。先不要急着按按钮，先看观察端是否每半秒更新一行状态消息。

### Task 3（任务三：先预测，再改变本地输入）

每次改变输入前先写预测。按下或切到触发侧时保持 2 秒，再观察 Serial Monitor。

| 输入动作 | 程序通常读到 | 我预测 `local_input` | 我预测 `observer_status` | 实际观察端证据 |
| --- | --- | --- | --- | --- |
| 松开 / 正常侧 | `HIGH` |  |  |  |
| 按下 / 触发侧 | `LOW` |  |  |  |
| 再次松开 / 正常侧 | `HIGH` |  |  |  |

如果观察端没有变化，先不要改代码。先判断是输入没有变、消息没有发、Serial Monitor 没看对端口，还是自己在看旧窗口。

### Task 4（任务四：比较本地状态和观察端状态）

完成对照表：

| 我在本地看到的动作 | ESP32 读到的状态 | 观察端显示 | 观察端是否可信 | 证据 |
| --- | --- | --- | --- | --- |
| 松开 / 正常侧 |  |  | 是 / 否 |  |
| 按下 / 触发侧 |  |  | 是 / 否 |  |

讨论两个问题：

- 如果只看 Serial Monitor，人能不能知道按钮刚才被按下过？
- 如果 Serial Monitor 停在旧的一行，人还能不能相信它代表现在的输入？

第二个问题会在 L3 继续处理。本节只确认“输入变化时，状态消息能同步更新”。

### Model（建模）

请画出本节信息链路图：

```text
Local Input
  ↓
ESP32 Read
  ↓
Serial Message
  ↓
Observer Display
  ↓
Human Observation
```

再用自己的话完成一句：

```text
观察端看到的状态不是按钮本身，而是 ________ 发出的 ________。
```

### Debug（调试）

如果观察端显示不符合预测，按下面顺序检查：

```text
本地输入动作 → ESP32 程序读数 → 串口消息 → Serial Monitor → 人的解释
```

| 检查点 | 看什么 |
| --- | --- |
| 本地输入动作 | 按钮 / 开关是否真的到教师标记的正常侧或触发侧 |
| 输入接法 | GPIO 27 和 GND 是否按固定配置连接 |
| 程序读数 | `INPUT_PULLUP` 是否存在，代码是否读取 `inputPin` |
| 串口消息 | 程序是否包含 `Serial.begin(9600)` 和 `Serial.println(...)` |
| Serial Monitor | Board / Port 是否正确，速率是否为 `9600` |
| 人的解释 | 是否把旧消息当成当前状态 |

改接线前先断开 USB。接好后请教师确认，再重新连接 USB、上传程序或打开 Serial Monitor。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 请同伴只看 Serial Monitor，不看按钮，判断现在输入处于哪个状态。
2. 把 `observer_status=ACTIVE` 改成 `observer_status=CHECK`，说明改变的是消息标签，不是输入本身。
3. 画出“Serial Monitor 只是观察端，不是按钮”的证据链。

挑战只围绕状态消息，不新增 LED、蜂鸣器、网页、Wi-Fi、云服务、第二块 ESP32 或 Raspberry Pi。

### Summary（总结）

请用自己的话完成三句话：

- 本节的本地输入是：____。
- 观察端显示的是：____。
- 如果观察端没有跟着按钮变化，我会先检查：____。

最后再看一遍本节模型：

```text
Button / Switch Input → ESP32 Read → Serial Message → Serial Monitor → Human Observation
```

今天不是为了做联网监控，而是看见一个最小系统关系：本地输入可以被采集端表达成消息，让观察端的人看见。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出本地输入、ESP32 读取、串口消息和 Serial Monitor 观察端。
- 学生能解释 Serial Monitor 看到的是消息，不是按钮本身。
- 学生能根据按下 / 松开预测 `local_input` 和 `observer_status`。
- 学生能完成输入 / 消息 / 观察端对照表。
- 学生能画出 `Button / Switch Input → ESP32 Read → Serial Message → Serial Monitor → Human Observation`。
- 学生遇到显示不一致时能沿输入、程序读数、串口消息、观察端和人的解释分段检查。

## What Not To Teach（不教学内容）

本节不讲：

- 网页状态页、浏览器地址、本地 AP、Wi-Fi 配网或无线通信。
- 云服务、数据库、账号、手机推送或公网访问。
- Raspberry Pi、Linux、PC 通用计算设备模型或本地服务。
- 第二块 ESP32、多设备组网或生产级监控。
- 串口底层协议、缓冲区、USB 驱动细节或完整 Arduino / ESP32 API。
