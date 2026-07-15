# J2-M1-L1 Button as Signal（按钮作为信号）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 程序怎样读到按钮按下 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 真实动作可以通过按钮变成程序可读取的输入信号 |
| 主要产出 | 输入链路图、按钮状态记录表、最小实验记录 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 说出按钮是本系统的输入设备。
2. 区分“按钮输入”和“LED 输出”。
3. 预测按钮按下或松开时程序读到的状态。
4. 画出 `Button Action → ESP32 Pin → Program Read`。
5. 当按钮没有效果时，沿输入链路做初步检查。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 确认 Arduino IDE、开发板驱动和示例工程可用。
- 准备一套可工作的按钮输入演示电路。
- 准备备用按钮、LED、电阻、跳线和 1–2 块备用 ESP32。
- 确认学生已见过 J1 的 LED 输出链路，或由教师快速复现。
- 默认使用半成品电路：LED 输出链路已接好并确认可用，学生只新增按钮到 GPIO 27 / GND 的输入路径。
- 如果学生不能在 3 分钟内确认按钮跨槽方向，使用教师预搭建按钮模块。
- 本节只使用 USB 给 ESP32 供电，不使用独立电池、电源模块或高电压供电。

### Experiment Setup（实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 面包板可用轻触按键或滑动开关 |
| 输入引脚 | GPIO 27 |
| 输入接法 | GPIO 27 → 按钮 → GND，程序使用 `INPUT_PULLUP` |
| 观察输出 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| 限流电阻 | 220Ω 或 330Ω，同一课堂尽量统一一种阻值 |
| LED 连接方式 | GPIO 23 → 电阻 → LED 正极；LED 负极 → GND |

使用 `INPUT_PULLUP` 时，按钮松开通常读到 `HIGH`，按钮按下通常读到 `LOW`。这和直觉相反，教师只需要把它作为本节固定规则说明，不展开上拉电阻理论。

本节默认不让学生重新搭建 LED 输出链路。LED 只作为反馈设备，主线是按钮输入怎样被程序读到。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 按钮 + LED 示例电路 | 1 套 | 课前验证和课堂演示 |
| 备用按钮或开关 | 每班备用 5–10 个 | 处理接触不良 |
| 备用 LED | 每班备用 5–10 个 | 处理损坏和方向误判 |
| 备用 220Ω / 330Ω 电阻 | 每班备用 5–10 个 | 替换丢失或损坏元件 |
| 备用跳线 | 每班备用 5–10 个 | 处理接触不良 |
| 备用 ESP32 板 | 1–2 块 | 处理开发板故障 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看到按钮动作，并提出“程序怎么知道” |
| 复用输出观察 | 10 分钟 | 确认 LED 只是反馈，不是本节主角 |
| 按钮接线演示 | 10 分钟 | 看见按钮、GPIO 27 和 GND 的输入路径 |
| 学生实验 | 25 分钟 | 只新增按钮输入线，并观察 LED 反馈 |
| 建模与调试 | 25 分钟 | 画输入链路图，处理按钮无反应 |
| 总结与小挑战 | 10 分钟 | 用自己的话解释模型 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`程序怎样读到按钮按下？`

先不要急着做复杂互动。先观察：你用手按下按钮，程序必须通过某条输入路径才能知道这件事。

### Pre-observation（前置观察：按钮不是输出）

教师先演示一个已经接好的系统。你按下按钮，LED 状态发生变化。

请先区分两件事：

| 元件 | 在本节的角色 |
| --- | --- |
| 按钮 | 输入设备，把真实动作带进系统 |
| LED | 输出设备，帮助我们看到程序读到了什么 |

今天的重点不是 LED 怎样亮，而是程序怎样读到按钮。

### Micro Knowledge（微知识：输入信号）

输入信号像一张小纸条，把真实世界发生的事告诉程序。按钮按下或松开时，ESP32 GPIO读到的状态会变化。程序不能直接“看见你的手”，它只能读取引脚上的信号。

本节不展开按钮内部结构、完整上拉 / 下拉电路或按钮去抖。

### Task 1（任务一：新增按钮输入路径）

今天使用固定接法：

```text
GPIO 27 → Button → GND
```

程序会使用 `INPUT_PULLUP`。本节只记住这个固定对应关系：

| 真实动作 | 程序通常读到 |
| --- | --- |
| 松开按钮 | `HIGH` |
| 按下按钮 | `LOW` |

先把对应关系记录下来，不需要推导完整电路。

LED 输出电路已经由教师确认可用。你只新增按钮输入：

1. 把按钮插在 Breadboard 上，请教师确认方向和跨槽位置。
2. 用跳线把按钮一侧接到 ESP32 GND。
3. 用跳线把按钮另一侧接到 ESP32 GPIO 27。
4. 接上 USB 前，请老师确认按钮、GPIO 27 和 GND。

如果按钮方向或跨槽位置不确定，先停下来，请老师换成预搭建按钮模块。

### Task 2（任务二：观察 LED 反馈）

为了看见程序是否读到了按钮，我们使用已经接好的 LED 输出：

```mermaid
flowchart LR
  USB[USB 供电] --> ESP32[ESP32 DevKit]
  BTN[Button] --> GPIO27[GPIO 27 输入]
  GND1[GND] --> BTN
  ESP32 --> GPIO23[GPIO 23 输出]
  GPIO23 --> R[220Ω/330Ω 电阻]
  R --> LED[LED 正极 → 负极]
  LED --> GND[ESP32 GND]
```

如果你看不到图，请按老师给出的接线图操作。

LED 输出链路保持不变：

```text
GPIO 23 → 电阻 → LED 正极；LED 负极 → GND
```

按钮是输入，LED 是反馈输出。不要把这两条路径混在一起。

观察结果时，只看外接 LED，不把 ESP32 板载 LED 当成本节实验输出。

### Input Checklist（输入检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| USB 还没有连接 |
| LED 输出链路已经由教师确认可用 |
| 按钮一侧连接到 GPIO 27 |
| 按钮另一侧连接到 GND |
| 我观察的是外接 LED，不是 ESP32 板载 LED |
| 程序中的 `buttonPin` 是 27 |
| 程序中的 `ledPin` 是 23 |
| 教师确认无误后，再连接 USB；不使用外接电池或电源模块 |

### Minimal Program（最小程序）

今天先重点看两件事：

- `int buttonState = digitalRead(buttonPin);`
- `if (buttonState == LOW)`

它们表示：读取按钮状态，并在“按下”这个状态出现时改变 LED。`pinMode(buttonPin, INPUT_PULLUP);` 是教师预设的固定接法规则。

```cpp
const int buttonPin = 27;
const int ledPin = 23;

void setup() {
  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int buttonState = digitalRead(buttonPin);

  if (buttonState == LOW) {
    digitalWrite(ledPin, HIGH);
  } else {
    digitalWrite(ledPin, LOW);
  }
}
```

想一想：

- 哪一行告诉 ESP32 GPIO 27 是输入？
- 哪一行读取按钮状态？
- 为什么按下按钮时判断的是 `LOW`？

### Experiment Record（实验记录）

#### Experiment 1（实验一：松开按钮）

保持按钮松开，观察 LED。先写预测，再看结果。

#### Experiment 2（实验二：按下按钮）

按下按钮并保持 2 秒，观察 LED。先写预测，再看结果。

#### Student Record Sheet（学生记录表）

| 我做了什么 | 我预测程序读到 | 我预测 LED 会怎样 | 实际发生了什么 |
| --- | --- | --- | --- |
| 松开按钮 | `HIGH` |  |  |
| 按下按钮 | `LOW` |  |  |

### Model（建模）

请先画输入链路：

```text
Button Action → ESP32 GPIO 27 → Program Read
```

再画完整观察链路：

```text
Button Action → ESP32 GPIO 27 → Program Read → ESP32 GPIO 23 → LED Feedback
```

想一想：这条链路里，哪一段是输入，哪一段是输出？

### Debug（调试）

如果按按钮没有按预期改变 LED，不直接说“坏了”。按下面顺序检查：

```text
真实动作 → 按钮与连接 → GND / 引脚 → 程序读取 → 可见反馈
```

| 检查点 | 看什么 |
| --- | --- |
| 真实动作 | 按钮是否真的按下或松开 |
| 按钮与连接 | 按钮是否跨槽插好，跳线是否松动 |
| GND / 引脚 | 按钮是否连接 GPIO 27 和 GND |
| 程序读取 | 程序里的 `buttonPin` 是否是 2，是否使用 `INPUT_PULLUP` |
| 可见反馈 | LED 是否仍按 GPIO 23 → 电阻 → LED → GND 连接 |

改接线前先停下来，请教师确认，并断开 USB 后再调整跳线。

如果 LED 一直亮或一直灭，优先检查按钮是否真的接到 GPIO 27 和 GND，再检查程序中按下是否判断为 `LOW`。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 让按钮按下时 LED 熄灭，松开时 LED 亮起。
2. 把按钮按下和松开的读数对应关系讲给同伴听。

挑战只改变输入和反馈的对应关系，不新增传感器、蜂鸣器、舵机、屏幕或通信。

### Summary（总结）

请用自己的话完成三句话：

- 这节课的输入设备是：____。
- 按钮按下时，程序通过 ____ 读到变化。
- 如果按钮没有效果，我会先检查：____。

最后再看一遍本节模型：`Real World Action → Button → Input Signal → Program Read`

今天不是为了记住 ESP32 的所有输入函数，而是看见一件事：真实动作可以通过输入设备变成程序可读取的信号。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出按钮是输入设备。
- 学生能解释 LED 在本节只是反馈输出。
- 学生能说明按下和松开对应不同读取状态。
- 学生能画出按钮输入链路。
- 学生遇到按钮无反应时能提出至少一个分段检查点。

## What Not To Teach（不教学内容）

本节不讲：

- 完整电子学理论。
- 按钮内部结构。
- 上拉 / 下拉电阻的完整推导。
- 按钮去抖。
- 状态机。
- Arduino API 全量用法。
- 多传感器、蜂鸣器、舵机、屏幕、ESP32 底层架构 / 无线能力、Raspberry Pi 或通信扩展。
