# J1-M1-L2 Change the Pattern（改变闪烁模式）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 改变程序规则怎样改变灯的节奏 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 时间规则可以改变同一输出设备的模式 |
| 主要产出 | 输出模式表、节奏预测记录、输出链路图 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 说明 LED 仍是同一个输出设备。
2. 区分“改变硬件”和“改变程序规则”。
3. 预测 `delay()` 数值变化时 LED 节奏怎样变化。
4. 用表格记录程序规则和可见输出模式。
5. 在灯不闪或节奏不对时，先检查程序规则，再检查输出链路。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J1-M1-L1` 的 ESP32 + 外接 LED 电路。
- 确认 GPIO 23、外接 LED、电阻、GND 和 USB 供电正常。
- 准备一个已上传成功的常亮程序和一个闪烁程序。
- 准备备用 LED、220Ω / 330Ω 电阻、跳线、USB 数据线和 1–2 块备用 ESP32。
- 本节默认不重新搭建电路，只复查 L1 已确认的输出链路；若重新搭建，教师应提供 L1 接线图或照片。
- 本节不新增硬件，不使用独立电池、电源模块或高电压供电。

### Experiment Setup（实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输出引脚 | GPIO 23 |
| 输出设备 | 外接 5mm LED |
| 限流电阻 | 220Ω 或 330Ω |
| 连接方式 | GPIO 23 → 电阻 → LED 正极；LED 负极 → GND |
| 板载 LED | 只作为教师辅助观察，不替代外接 LED |

本节沿用 L1 接线。学生不重新设计电路，只确认输出链路仍然正确。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复现 L1 输出 | 10 分钟 | 确认同一个 LED 能被程序控制 |
| 观察闪烁 | 15 分钟 | 看见灯的节奏由程序规则决定 |
| 修改时间规则 | 25 分钟 | 改变 `delay()` 并记录变化 |
| 建模与预测 | 20 分钟 | 用表格表示规则和输出模式 |
| 调试 | 10 分钟 | 区分程序问题和接线问题 |
| 总结 | 10 分钟 | 说出“同一硬件，不同规则” |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`改变程序规则怎样改变灯的节奏？`

这节课不换硬件。我们使用同一个 ESP32、同一个 GPIO 23、同一个外接 LED，只改变程序里的时间规则。

### Circuit Diagram（线路图：沿用 L1 的输出电路）

本节不重新设计电路，沿用 L1 的外接 LED 输出电路：

```mermaid
flowchart LR
  GPIO23[GPIO 23] --> R[220Ω/330Ω 电阻]
  R --> LED[外接 LED 正极]
  LED --> GND[GND]
```

这张图只说明连接关系，不是面包板孔位图。你只需要确认三件事：

- GPIO 23 经过电阻接到外接 LED 正极。
- LED 负极回到 GND。
- 观察结果时，只看外接 LED。

LED 正极通常是长脚，负极通常是短脚；不确定时按教师标记。需要改线时，先断开 USB 并请老师确认。

### Task 1（任务一：看见闪烁）

上传或运行教师给出的闪烁程序：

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

先只看四行：

- `digitalWrite(ledPin, HIGH);`
- `delay(1000);`
- `digitalWrite(ledPin, LOW);`
- `delay(1000);`

它们表示：亮一会儿，灭一会儿，再重复。

这里先只记住：`delay()` 里的数字越大，等待越久；`1000` 大约是 1 秒。

### Task 2（任务二：改变节奏）

每轮只改变一个时间规则：把两个 `delay()` 改成同一个数字，重新上传后观察外接 LED。

| 程序规则 | 我预测的节奏 | 实际看到的节奏 |
| --- | --- | --- |
| `delay(1000)` / `delay(1000)` |  |  |
| `delay(500)` / `delay(500)` |  |  |
| `delay(2000)` / `delay(2000)` |  |  |

不要同时改接线和程序。今天要观察的是：同一条输出链路，在不同时间规则下会出现不同模式。

### Task 3（任务三：做一个简单模式）

如果前三组实验稳定完成，可以看教师演示“短短长”。如果你要自己尝试，把 `loop()` 里原来的四行替换成下面这段：

```cpp
digitalWrite(ledPin, HIGH);
delay(300);
digitalWrite(ledPin, LOW);
delay(300);
digitalWrite(ledPin, HIGH);
delay(300);
digitalWrite(ledPin, LOW);
delay(300);
digitalWrite(ledPin, HIGH);
delay(1000);
digitalWrite(ledPin, LOW);
delay(1000);
```

这不是必须完成的核心任务。先保证你能解释前面的三种节奏。

### Model（建模）

请用自己的话补全：

```text
时间规则 → ESP32 GPIO 23 → LED → 看得见的节奏
```

| 我改了什么 | 哪个部分变了 | 哪个部分没变 |
| --- | --- | --- |
| `delay()` 数字 |  |  |
| GPIO 23 接线 |  |  |
| LED |  |  |

### Debug（调试）

如果 LED 没有按预期闪烁，按下面顺序检查：

| 检查点 | 看什么 |
| --- | --- |
| 程序是否重新上传 | 修改后有没有再次上传 |
| 时间规则 | `delay()` 数字是否改在正确位置 |
| 输出状态 | 是否仍有 `HIGH` 和 `LOW` |
| 外接 LED | 观察的是不是外接 LED |
| 输出链路 | GPIO 23、电阻、LED、GND 是否仍正确 |

改接线前先断开 USB，并请老师确认。

### Summary（总结）

请完成三句话：

- 本节没有改变的硬件是：____。
- 本节改变的程序规则是：____。
- 灯的节奏变化说明：____。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能说出 LED 仍是同一个输出设备。
- 学生能解释 `delay()` 数字和可见节奏之间的关系。
- 学生能在修改前预测节奏变化。
- 学生能把“硬件不变、规则改变、输出模式改变”说清楚。
- 学生调试时能先查程序规则，再查输出链路。

## What Not To Teach（不教学内容）

本节不讲：

- 精确计时原理。
- 非阻塞计时。
- `millis()`。
- PWM 与亮度控制。
- 多个 LED。
- 输入、传感器或条件判断。
