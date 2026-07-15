# J3-M4-L1 State Changes the Reaction（状态改变反应）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 为什么同样按一下按钮，有时灯亮，有时灯灭 |
| 唯一主要新变量 | 当前状态参与下一次反应 |
| 主要产出 | 两状态转换图、当前状态记录表、一次预测说明 |

本节只建立两种状态：`LED_OFF` 和 `LED_ON`。按钮只表示一次已经被教师程序处理好的输入事件，不讲按钮去抖、长按、事件队列或中断。

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 说出状态是系统当前记住的情况。
2. 解释同一个按钮事件会根据当前状态得到不同结果。
3. 在按按钮前，根据当前状态预测下一状态。
4. 用两状态图表达 `Input Event + Current State -> Next State -> Output`。
5. 反应不符合预测时，先检查输入事件、状态记录和 LED 输出。

### Fixed Configuration（固定配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 输入设备 | 教师固定接法的按钮 |
| 输入引脚 | GPIO 27，程序使用 `INPUT_PULLUP` |
| 输出设备 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| 观察证据 | LED 和 Serial Monitor，固定 `9600` |

教师课前提供可工作的半成品程序。程序里可以有教师预处理按钮事件的函数，但学生本节只把它当成“一次按钮事件”的来源。

### Fixed Wiring（固定接线）

- 按钮一端接 GPIO 27，另一端接 GND；程序使用 `INPUT_PULLUP`，所以按下时读数为 `LOW`。
- LED 使用 220Ω / 330Ω 电阻限流：GPIO 23 -> 电阻 -> LED 长脚，LED 短脚 -> GND。
- 重新插拔或调整接线前先断开 USB；教师先用基准程序确认按钮和 LED 都可工作。
- 学生本节不重新选择引脚、不改变供电方式、不绕过限流电阻。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 保存状态并执行规则 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| 按钮 | 每组 1 个，教师备用 1-2 个 | 产生一次输入事件 |
| LED 和 220Ω / 330Ω 电阻 | 每组 1 套，教师备用 2-3 套 | 显示当前状态 |
| Breadboard 和跳线 | 每组 1 套 | 固定连接 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`同样按一下按钮，为什么有时灯亮，有时灯灭？`

J3-M1 到 J3-M3 主要看当前输入怎样影响输出。今天新增一个东西：系统会记住自己现在是 `LED_OFF` 还是 `LED_ON`。

```text
Button Event + Current State -> Next State -> LED Output
```

### Micro Knowledge（微知识：状态是系统现在记住的情况）

状态不是新的传感器，也不是新的输出。状态是一条临时记录，例如“灯现在是亮的”。同一个按钮事件遇到不同状态，会得到不同下一状态。

本节不展开：有限状态机定义、按钮去抖算法、中断、事件队列、多状态菜单。

### Task 1（任务一：预测一次切换）

教师先展示当前状态。学生按按钮前完成预测。

| 当前状态 | 输入事件 | 我预测下一状态 | 我预测 LED | 实际证据 |
| --- | --- | --- | --- | --- |
| `LED_OFF` | 按一下 | `LED_ON` | 亮 |  |
| `LED_ON` | 按一下 | `LED_OFF` | 灭 |  |

### Task 2（任务二：上传两状态示例程序）

下面程序把按钮事件、切换前状态和切换后状态打印出来。`readOneButtonEvent()` 是教师提供的事件读取函数，学生只使用它的结果，不研究去抖细节。

```cpp
const int buttonPin = 27;
const int ledPin = 23;

bool ledOn = false;
bool lastPressed = false;

bool readOneButtonEvent() {
  bool pressed = (digitalRead(buttonPin) == LOW);
  bool eventHappened = pressed && !lastPressed;
  lastPressed = pressed;
  delay(30);  // Teacher-prepared event filter; not the lesson focus.
  return eventHappened;
}

void printState(const char *label) {
  Serial.print(label);
  Serial.print(" state=");
  Serial.println(ledOn ? "LED_ON" : "LED_OFF");
}

void setup() {
  Serial.begin(9600);
  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, LOW);
  printState("START");
}

void loop() {
  if (readOneButtonEvent()) {
    printState("BEFORE");
    ledOn = !ledOn;
    digitalWrite(ledPin, ledOn ? HIGH : LOW);
    printState("AFTER");
  }
}
```

### Task 3（任务三：画两状态图）

把观察结果画成箭头图：

```text
[LED_OFF] -- button event --> [LED_ON]
[LED_ON]  -- button event --> [LED_OFF]
```

再用自己的话写一句：

```text
同样按一下按钮，结果不同，是因为系统先看了 ________。
```

### Debug Hints（调试提示）

| 现象 | 先检查哪一段 |
| --- | --- |
| 按钮没有任何反应 | 输入事件是否出现，Serial Monitor 是否有 `BEFORE` |
| Serial Monitor 有状态变化，但 LED 不变 | LED 输出链路 |
| LED 变化了，但预测表错了 | 当前状态是否记录错 |
| 一次按下变化多次 | 教师预处理事件或按住时间，不在本节展开算法 |

### Summary（总结）

请完成三句话：

- 状态表示系统现在：____。
- 本节的输入事件是：____。
- 同样按一下按钮会有不同结果，因为：____。

## Assessment Signals（评估信号）

- 学生能在按下前说出当前状态。
- 学生能预测下一状态。
- 学生能画出两状态转换图。
- 学生能说明按钮不是直接决定亮灭，按钮事件要和当前状态一起决定下一状态。

## What Not To Teach（不教学内容）

本节不讲按钮去抖算法、中断、事件队列、多状态菜单、无线通信、第二块 ESP32、Raspberry Pi、网页或云服务。
