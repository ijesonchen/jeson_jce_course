# J2-M1-L2 Count the Press（计数按下次数）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 系统怎样记录多次按钮输入 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 输入事件计数 |
| 主要产出 | 按压事件记录表、计数变化表、输入事件链路图 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分“按钮当前是否按下”和“按钮已经被按了几次”。
2. 说明一次按下动作可以被当作一个输入事件。
3. 用 `pressCount` 记录按钮按下事件出现的次数。
4. 根据按钮按下次数预测 LED 会闪几下。
5. 用表格表达 `Button Press Event → Count + 1 → LED Feedback`。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J2-M1-L1` 的 ESP32 + 按钮 + 外接 LED 电路。
- 确认 GPIO 27、按钮、GND、GPIO 23、外接 LED、电阻和 USB 供电正常。
- 准备一份已能运行的半成品程序，学生优先修改计数行，不从空白文件开始写。
- 准备备用按钮、LED、220Ω / 330Ω 电阻、跳线、USB 数据线和 1–2 块备用 ESP32。
- 默认使用半成品电路：按钮输入链路和 LED 输出链路都已由教师确认可用。
- 本节不新增硬件，不使用独立电池、电源模块或高电压供电。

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

使用 `INPUT_PULLUP` 时，按钮松开通常读到 `HIGH`，按钮按下通常读到 `LOW`。本节沿用 L1 的固定规则，不展开上拉 / 下拉电路推导。

本节默认不让学生重新搭建按钮和 LED 电路。学生主要观察同一个输入链路如何从“读到当前状态”扩展为“记录事件次数”。

### Starter Code Strategy（半成品代码策略）

学生不从空白程序开始。教师提供可运行的半成品程序，其中接线、引脚、LED 闪烁函数和“等按钮松开”的辅助代码都已经写好。学生先理解并修改一行：

```cpp
pressCount = pressCount + 1;
```

这行代码是本节核心。`pressCount` 像程序里的临时记分牌，每出现一次新的按下事件，数字就增加 1。

本节不要求学生解释完整状态机，不讲按钮去抖，也不把 `while`、函数封装或闪烁细节作为考点。它们只是让半成品程序能稳定展示“按一次，计数加一”。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复现 L1 输入反馈 | 10 分钟 | 确认按钮输入和 LED 输出都可用 |
| 引入按压事件 | 10 分钟 | 区分当前状态和一次按下事件 |
| 运行半成品程序 | 20 分钟 | 看见每按一次计数增加一次 |
| 修改计数规则 | 20 分钟 | 只改变计数行，记录 LED 闪烁次数 |
| 建模与记录 | 20 分钟 | 画输入事件链路图，完成事件记录表 |
| 总结与小挑战 | 10 分钟 | 用自己的话解释“系统记住次数” |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`系统怎样记录多次按钮输入？`

上一节课里，程序能读到按钮当前是按下还是松开。今天不换硬件，只让程序多记一件事：按钮已经被按下了几次。

### First Separate Two Things（先区分两件事）

| 观察内容 | 例子 | 本节怎么用 |
| --- | --- | --- |
| 当前状态 | 现在按钮是按下还是松开 | 帮程序发现一次按下 |
| 输入事件 | 出现了一次新的按下动作 | 让计数加 1 |

如果你一直按住按钮不放，本节只把它当作一次按下事件。等你松开后再按，才算下一次。

### Micro Knowledge（微知识：输入事件计数）

输入事件计数像给按钮动作记分。程序不只看“按钮现在是什么状态”，还会在一次新的按下出现时，把计数加 1。这个数字存在程序运行时的临时记忆里，断电或重新上传程序后会从头开始。

本节不展开完整状态机、按钮去抖或长期存储。

### Circuit Diagram（线路图：沿用 L1 的输入和反馈电路）

本节沿用 L1 的固定接法：

```mermaid
flowchart LR
  USB[USB 供电] --> ESP32[ESP32 DevKit]
  BTN[Button] --> GPIO27[GPIO 27 输入]
  GND1[GND] --> BTN
  ESP32 --> GPIO23[GPIO 23 输出]
  GPIO23 --> R[220Ω/330Ω 电阻]
  R --> LED[外接 LED 正极 → 负极]
  LED --> GND[ESP32 GND]
```

按钮输入路径：

```text
GPIO 27 → Button → GND
```

LED 反馈路径：

```text
GPIO 23 → 电阻 → LED 正极；LED 负极 → GND
```

观察结果时，只看外接 LED，不把 ESP32 板载 LED 当成本节实验输出。

### Input Checklist（输入检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 连接 USB 前，按钮和 LED 链路已由教师确认 |
| 按钮输入链路已经由教师确认可用 |
| LED 输出链路已经由教师确认可用 |
| 按钮一侧连接到 GPIO 27 |
| 按钮另一侧连接到 GND |
| 程序中的 `buttonPin` 是 27 |
| 程序中的 `ledPin` 是 23 |
| 教师确认无误后，再连接 USB；不使用外接电池或电源模块 |

### Task 1（任务一：运行半成品程序）

先上传教师给出的半成品程序。它会用 LED 闪烁次数显示按钮已经被按下了几次。

学生先只看这三处：

- `int pressCount = 0;`
- `pressCount = pressCount + 1;`
- `showCount(pressCount);`

它们表示：先从 0 次开始；每出现一次新的按下，次数加 1；LED 用闪烁次数显示当前计数。

下面是教师提供的完整程序，用来保证实验能运行。学生不需要解释 `while`、`for` 或函数封装。

```cpp
const int buttonPin = 27;
const int ledPin = 23;

int pressCount = 0;

void setup() {
  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int buttonState = digitalRead(buttonPin);

  if (buttonState == LOW) {
    pressCount = pressCount + 1;

    if (pressCount > 5) {
      pressCount = 1;
    }

    showCount(pressCount);

    while (digitalRead(buttonPin) == LOW) {
      delay(10);
    }

    delay(50);
  }
}

void showCount(int count) {
  for (int i = 0; i < count; i++) {
    digitalWrite(ledPin, HIGH);
    delay(200);
    digitalWrite(ledPin, LOW);
    delay(200);
  }
  delay(600);
}
```

`if (pressCount > 5) { pressCount = 1; }` 只是为了避免 LED 一次闪太久。本节最多观察 1 到 5 次循环。

### Task 2（任务二：预测并记录）

每次按下前先预测 LED 会闪几下，再按按钮观察。

| 我做了什么 | 我预测 `pressCount` 会变成 | 我预测 LED 闪几下 | 实际发生了什么 |
| --- | --- | --- | --- |
| 第 1 次按下 | 1 | 1 |  |
| 第 2 次按下 | 2 | 2 |  |
| 第 3 次按下 | 3 | 3 |  |
| 第 4 次按下 | 4 | 4 |  |
| 第 5 次按下 | 5 | 5 |  |
| 第 6 次按下 | 1 | 1 |  |

如果你按住不放，先观察 LED 是否只显示一次计数。然后松开，再按下一次。

### Optional Task（可选任务：只改计数行）

如果前面的 `+1` 计数已经稳定完成，可以尝试只改计数行。先不要改接线，也不要改 LED 闪烁函数。只把这行：

```cpp
pressCount = pressCount + 1;
```

改成：

```cpp
pressCount = pressCount + 2;
```

重新上传后，再记录三次按钮输入。这个任务不是本节必做内容。

| 我做了什么 | 计数规则 | 我预测 LED 闪几下 | 实际发生了什么 |
| --- | --- | --- | --- |
| 第 1 次按下 | 每次 +2 | 2 |  |
| 第 2 次按下 | 每次 +2 | 4 |  |
| 第 3 次按下 | 每次 +2 | 1 |  |

第三次可能回到 1，因为程序仍然限制显示范围为 1 到 5。这里重点不是数学游戏，而是看见：同一个按钮事件，可以改变程序记录的数字。

实验完成后，把计数行改回：

```cpp
pressCount = pressCount + 1;
```

### Model（建模）

请画出本节的输入事件链路：

```text
Button Press Event → pressCount + 1 → LED flashes count times
```

再用自己的话补全：

| 系统部分 | 本节发生了什么 |
| --- | --- |
| 真实动作 | 我按下按钮 |
| 输入设备 | 按钮把动作带到 GPIO 27 |
| 程序记录 | `pressCount` 增加 |
| 可见反馈 | LED 闪烁对应次数 |

想一想：上一节课的重点是程序读到按钮状态；这一节课多了什么？

### Debug（调试）

如果按按钮没有按预期计数，不直接说“坏了”。按下面顺序检查：

| 检查点 | 看什么 |
| --- | --- |
| 真实动作 | 是否真的按下并松开按钮 |
| 输入链路 | 按钮是否连接 GPIO 27 和 GND |
| 程序读取 | `buttonPin` 是否是 2，是否使用 `INPUT_PULLUP` |
| 计数行 | 是否仍有 `pressCount = pressCount + 1;` 或本轮指定的规则 |
| 显示范围 | 是否因为超过 5 次回到 1 |
| 可见反馈 | 外接 LED 是否仍按 GPIO 23 → 电阻 → LED → GND 连接 |

改接线前先停下来，请教师确认，并断开 USB 后再调整跳线。

如果 LED 闪很多下或看不清次数，先把计数范围保持在 1 到 5，不要继续增加复杂显示方式。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 把最大显示次数从 5 改成 3，预测第 4 次按下会怎样。
2. 让同伴按按钮，你只看 LED 闪烁次数，判断这是第几次输入事件。
3. 解释为什么一直按住按钮不应该被算成很多次。

挑战只改变计数范围或观察方式，不新增传感器、蜂鸣器、舵机、屏幕或通信。

### Summary（总结）

请用自己的话完成三句话：

- 本节记录的输入事件是：____。
- `pressCount` 的作用是：____。
- 一次新的按钮按下出现时，程序会：____。

最后再看一遍本节模型：

```text
Button Press Event → Count + 1 → LED Feedback
```

今天不是为了学习完整状态机，也不是为了解决按钮抖动的所有问题。今天只看见一件事：系统可以把多次输入事件记录成一个会变化的数字。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能区分按钮当前状态和一次按下事件。
- 学生能解释 `pressCount` 记录的是按下事件次数。
- 学生能在按按钮前预测 LED 闪烁次数。
- 学生能画出 `Button Press Event → Count + 1 → LED Feedback`。
- 学生遇到计数异常时能先检查输入链路和计数行。

## What Not To Teach（不教学内容）

本节不讲：

- 完整状态机。
- 按钮去抖。
- 长期存储或断电保存。
- 复杂计数显示。
- Arduino API 全量用法。
- 多传感器、蜂鸣器、舵机、屏幕、ESP32 底层架构 / 无线能力、Raspberry Pi 或通信扩展。
