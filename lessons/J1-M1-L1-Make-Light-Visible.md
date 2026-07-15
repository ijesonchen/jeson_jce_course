# J1-M1-L1 Make Light Visible（让灯变得可见）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 程序怎样让一盏灯亮起来 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 程序规则可以控制输出设备 |
| 主要产出 | 输出链路图、预测记录、最小实验记录 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 说出 LED 是本系统的输出设备。
2. 区分“开关直接控制 LED”和“程序控制 LED”。
3. 预测程序输出 `HIGH` 或 `LOW` 时 LED 的变化。
4. 画出 `Program Rule → ESP32 GPIO → LED → Visible Light`。
5. 当 LED 不亮时，沿输出链路做初步检查。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 确认 Arduino IDE、开发板驱动和示例工程可用。
- 如果不熟悉 Arduino IDE，先按 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` 完成安装、选板、选端口和上传测试。
- 准备一套可工作的演示电路。
- 准备备用 LED、电阻、跳线和 1–2 块备用 ESP32。
- 本节只使用 USB 给 ESP32 供电，不使用独立电池、电源模块或高电压供电。

### Experiment Setup（实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输出引脚 | GPIO 23 |
| 输出设备 | 外接 5mm LED |
| 限流电阻 | 220Ω 或 330Ω，同一课堂尽量统一一种阻值 |
| 连接方式 | GPIO 23 → 电阻 → LED 正极；LED 负极 → GND |
| 板载 LED | 只作为教师辅助观察，不替代外接 LED |

LED 正极通常是长脚，负极通常是短脚；如果元件已剪脚或标记不清，以教师标记为准。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + LED 示例电路 | 1 套 | 课前验证和课堂演示 |
| 开关直接控制半成品电路 | 1 套 | 用于前置观察 |
| 备用 LED | 每班备用 5–10 个 | 处理损坏和方向误判 |
| 备用 220Ω / 330Ω 电阻 | 每班备用 5–10 个 | 替换丢失或损坏元件 |
| 备用跳线 | 每班备用 5–10 个 | 处理接触不良 |
| 备用 ESP32 板 | 1–2 块 | 处理开发板故障 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看到灯亮，并提出“谁在控制它” |
| 直接控制观察 | 15 分钟 | 用开关和连接路径理解可见输出 |
| 程序控制演示 | 15 分钟 | 看到程序规则进入输出链路 |
| 学生实验 | 15 分钟 | 修改 `HIGH/LOW` 并观察 LED |
| 建模与调试 | 25 分钟 | 画输出链路图，处理灯不亮 |
| 总结与小挑战 | 10 分钟 | 用自己的话解释模型 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`程序怎样让一盏灯亮起来？`

先不要急着记很多新词。先观察：灯亮起来，一定有某种路径，也一定有某种控制。

### Pre-observation（前置观察：看开关怎样控制灯）

先看教师演示的前置观察。它不是今天的最终目标，只是帮助你先看见连接路径。

开关直接控制由教师演示或半成品电路观察，学生不需要独立搭建完整开关电路。

如果需要一个更容易复现的教师安全电源，教师可以复用已经通过 USB 供电的 ESP32：使用开发板上标为 `VIN`、`5V`、`VBUS` 或类似名称的电源脚与 `GND`，形成 `ESP32 VIN/5V → Switch → Resistor → LED → GND`。不同 ESP32 开发板标注可能不同，教师课前按本班板卡确认；学生只观察，不自行把线接到电源脚。

教师演示的连接关系：

```text
Teacher-safe Power / 教师预制安全电源 → Switch → Resistor → LED → GND
```

微知识：USB 供电时，ESP32 的 `VIN` / `5V` 与 `GND` 之间通常接近 USB 的 5V；GPIO 输出仍按 3.3V 逻辑理解，不把 GPIO 当成 5V 电源。LED 点亮时自身会占掉一部分电压，这叫 LED 正向电压；剩下的电压由电阻承担，所以 LED 路径中必须有 220Ω 或 330Ω 限流电阻。

观察并记录：

| 改变 | 预测 LED 会怎样 | 实际看到什么 |
| --- | --- | --- |
| 开关闭合 |  |  |
| 开关断开 |  |  |
| 教师演示 LED 方向反了 |  |  |

### Micro Knowledge（微知识：LED 有方向）

LED 像一扇只能朝一个方向打开的小门。方向接对时灯会亮，方向接反时灯不会亮。你现在只需要知道 LED 有方向，接线时注意长脚、短脚或教师标记。

### Task 2（任务二：让程序控制灯）

现在把“手按开关”换成“程序规则”。今天真正要搭建的核心实验只包括这一条连接：

```mermaid
flowchart LR
  USB[USB 供电] --> ESP32[ESP32 DevKit]
  ESP32 --> GPIO23[GPIO 23]
  GPIO23 --> R[220Ω/330Ω 电阻]
  R --> LED[LED 正极 → 负极]
  LED --> GND[ESP32 GND]
```

如果看不到图，请按老师投屏或白板图理解同样的连接关系。

按顺序搭建：

1. 把 LED 短脚接到 GND 一侧。
2. 把 LED 长脚接到电阻。
3. 把电阻另一端接到 GPIO 23。
4. 接上 USB，并请老师确认 LED 方向和接线。

接线图里的 `GPIO 23`，和代码里的数字 `23`，说的是同一个引脚。

前面的开关演示和这里的程序控制，控制的都是同一条输出链路。不同点是：前者由开关充当控制点，后者由程序通过 ESP32 引脚充当控制点。

本节默认使用外接 LED：`GPIO 23 → 电阻 → LED → GND`。板载 LED 只作为教师排查时的辅助观察，不替代外接 LED。观察和排错都以外接 LED 为准。

### Micro Knowledge（微知识：电阻保护 LED）

电阻像一个保护栏，让通过 LED 的电流不要太大。你现在只需要记住：LED 通常需要和一个合适的电阻一起使用，电阻要在 LED 的路径上。

### Wiring Checklist（接线检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| USB 已连接 ESP32，但没有外接电池或电源模块 |
| 跳线从 GPIO 23 接到电阻 |
| 电阻接到 LED 正极 |
| LED 负极接到 GND |
| LED 方向经过教师确认 |
| 程序中的 `ledPin` 是 23 |

### Minimal Program（最小程序）

今天先重点看两行：

- `pinMode(ledPin, OUTPUT);`
- `digitalWrite(ledPin, HIGH);`

它们表示：把这个引脚设为输出，并让灯亮起来。

```cpp
const int ledPin = 23;

void setup() {
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, HIGH);
}

void loop() {}
```

想一想：

- 哪一行告诉 ESP32 这个引脚是输出？
- 哪一行让 LED 亮？
- 如果把 `HIGH` 改成 `LOW`，你预测会发生什么？

### Experiment Record（实验记录）

#### Experiment 1（实验一：让灯亮）

保持示例程序里的 `digitalWrite(ledPin, HIGH);` 不变。上传成功后，再观察外接 LED。

#### Experiment 2（实验二：让灯灭）

把示例程序里的 `HIGH` 改成 `LOW`，重新上传后观察 LED。

#### Student Record Sheet（学生记录表）

| 我改了什么 | 我预测 LED 会怎样 | 实际发生了什么 | 我认为原因是 |
| --- | --- | --- | --- |
| `digitalWrite(ledPin, HIGH)` |  |  |  |
| `digitalWrite(ledPin, LOW)` |  |  |  |

#### Optional Demo（可选演示：让灯闪一下）

教师提示：如果前两个实验进展顺利，可以演示闪烁代码。它不是所有学生必须完成的核心实验。

```cpp
const int ledPin = 23;

void setup() {
  pinMode(ledPin, OUTPUT);
}

void loop() {
  digitalWrite(ledPin, HIGH);
  delay(1000);
  digitalWrite(ledPin, LOW);
  delay(1000);
}
```

这里只需要知道：

- `HIGH`：输出让 LED 亮的状态。
- `LOW`：输出让 LED 灭的状态。
- `delay(1000)`：等一会儿，让变化能被眼睛看见。

### Model（建模）

请画两条链路。

第一条是直接控制：

```text
Switch → LED → Visible Light
```

第二条是程序控制：

```text
Program Rule → ESP32 GPIO → LED → Visible Light
```

想一想：两条链路哪里一样，哪里不同，谁代替了开关？

### Debug（调试）

如果 LED 没有按预期亮起，不直接说“坏了”。按下面顺序检查：

```text
可见输出 → 连接路径 → LED 方向与电阻 → 供电/接地 → ESP32 GPIO 与程序
```

| 检查点 | 看什么 |
| --- | --- |
| 可见输出 | LED 有没有亮 |
| 连接路径 | 跳线是否插在预期位置 |
| LED 与电阻 | LED 方向、电阻是否在路径上 |
| 供电与接地 | ESP32 是否连接，GND 是否接好 |
| 引脚与程序 | 程序里的引脚号是否对应 |

改接线前先停下来，请教师确认，并断开 USB 后再调整跳线。

如果板载 LED 亮了、外接 LED 没亮，优先检查外接 LED 方向、电阻位置、GND 和 GPIO 23 这条外接链路。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 让 LED 闪得更慢。
2. 让 LED 闪得更快。
3. 如果时间允许，让 LED 形成“短短长”的节奏。

挑战只改变输出模式，不新增蜂鸣器、舵机、屏幕或传感器。

### Summary（总结）

请用自己的话完成三句话：

- 这节课的输出设备是：____。
- 开关控制 LED 和程序控制 LED 的不同是：____。
- 如果灯不亮，我会先检查：____。

最后再看一遍本节模型：`Program Rule → ESP32 GPIO → LED → Visible Light`

今天不是为了记住 ESP32 的所有函数，而是看见一件事：程序规则可以通过输出设备改变真实世界。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出 LED 是输出设备。
- 学生能解释 `HIGH` 和 `LOW` 会让 LED 发生什么变化。
- 学生能区分开关直接控制和程序控制。
- 学生能画出程序控制输出链路。
- 学生遇到灯不亮时能提出至少一个分段检查点。

## What Not To Teach（不教学内容）

本节不讲：

- 欧姆定律计算。
- LED 和二极管内部结构。
- PWM 与亮度控制。
- Arduino API 全量用法。
- `loop()` 和 `delay()` 的完整编程语义。
- 输入、传感器和条件判断。
- 蜂鸣器、舵机、屏幕、ESP32 底层架构 / 无线能力、Raspberry Pi 或通信扩展。
