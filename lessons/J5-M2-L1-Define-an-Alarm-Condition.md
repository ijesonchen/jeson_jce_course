# J5-M2-L1 Define an Alarm Condition（定义报警条件）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 简单报警系统怎样判断什么算异常 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 哪个输入状态被定义为异常 |
| 主要产出 | 正常 / 异常输入表、报警触发规则图、一次预测说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出按钮 / 开关是报警系统的输入设备，LED 是报警反馈输出。
2. 解释“异常”不是硬件自带的意义，而是程序规则定义出来的。
3. 在改变异常条件前，预测 LED 会在哪个输入状态下亮起。
4. 只修改异常条件这一行，观察报警触发时机怎样改变。
5. 画出 `Input State → Alarm Condition → LED Feedback`。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M2 Simple Alarm` 的 ESP32 + 按钮 / 开关 + LED 硬件契约。
- 准备一套可工作的 ESP32 + 按钮 / 开关 + LED 示例系统。
- 默认使用教师预搭建或半成品电路；学生先理解输入状态和报警规则，不重新探索多种接法。
- 教师提前确认按钮 / 开关的固定输入接法、LED 方向、限流电阻、GND 和默认异常条件。
- 教师在白板上写清本节固定对应关系：使用 `INPUT_PULLUP` 时，按下通常读到 `LOW`，松开通常读到 `HIGH`。
- 教师固定一种输入设备和一句课堂语言，例如“按下 / 触发侧代表异常”或“松开 / 正常侧代表正常”。本节不让学生在按钮、拨动开关和不同故事意义之间来回切换。
- 准备备用按钮或开关、LED、电阻、跳线、USB 数据线和 1-2 块备用 ESP32。
- 本节不加入状态保持，输入恢复正常后 LED 应立刻关闭。

本节默认不使用蜂鸣器。若教师单独演示声音报警，只能使用课前确认的低电流有源蜂鸣器模块，低音量、短响，不让学生贴近耳朵测试，不让学生自行改变供电或接线。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 面包板按钮或教师固定的开关 |
| 输入引脚 | GPIO 27 |
| 输入接法 | GPIO 27 → 按钮 / 开关 → GND，程序使用 `INPUT_PULLUP` |
| 输出设备 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 观察证据 | 外接 LED 和 Serial Monitor，固定 `9600` |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

观察输出时只看外接 LED，不把 ESP32 板载 LED 当成本节实验输出。Raspberry Pi、无线通信、网页界面、云服务和第二块 ESP32 不进入本节。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 按钮 / 开关 + LED 示例系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 读取输入并运行报警规则 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| Breadboard | 每组 1 块 | 固定输入和输出连接 |
| 按钮 / 开关 | 每组 1 个，教师备用 2-4 个 | 产生正常 / 异常输入状态 |
| LED | 每组 1 个，每 5 组备用 2-3 个 | 显示当前报警反馈 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每 5 组备用 1-2 个 | LED 限流 |
| 跳线 | 每组 4-8 根，每班备用 10-20 根 | 连接输入、输出和 GND |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看到同一个按钮状态可以被解释成正常或异常 |
| 固定输入输出确认 | 15 分钟 | 明确 GPIO 27、GPIO 23、`INPUT_PULLUP` 和 LED 反馈 |
| 默认异常条件实验 | 20 分钟 | 观察按下作为异常时 LED 怎样反应 |
| 改变异常条件 | 25 分钟 | 只修改触发条件并记录变化 |
| 建模与调试 | 10 分钟 | 完成报警触发规则图 |
| 总结与小挑战 | 10 分钟 | 用异常规则解释报警系统 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`简单报警系统怎样判断什么算异常？`

报警系统不会自己知道“危险”是什么意思。它先读到一个输入状态，再按照程序规则判断这个状态是不是异常。今天只研究这一层：哪个输入状态会触发报警反馈。

### Micro Knowledge（微知识：异常由规则定义）

同一个按钮动作可以代表不同意义。按下按钮可以代表“门被打开”，也可以代表“确认安全”，关键看我们在系统里怎样定义。报警系统里的“异常”不是按钮天然带来的，而是程序把某个输入状态写成需要提醒人的状态。本节只讨论一个二选一的异常条件，不讨论真实安防系统和多传感器判断。

本节不展开：真实安防设备、按钮去抖、上拉电阻理论、多级报警或状态机。

### Task 1（任务一：确认输入和输出角色）

本节固定输入链路：

```text
Button / Switch → ESP32 GPIO 27 → Program Read
```

本节固定输出链路：

```text
ESP32 GPIO 23 → 220Ω/330Ω Resistor → LED → GND
```

合起来是：

```text
Input State → Alarm Condition → LED Feedback
```

请先在表格里写出每个部分的角色：

| 系统部分 | 本节具体对象 | 角色 |
| --- | --- | --- |
| Input | 按钮 / 开关，GPIO 27 |  |
| Transform | 异常条件规则 |  |
| Output / Feedback | 外接 LED，GPIO 23 |  |

接线和改线前先断开 USB。看不清 GPIO、GND 或 LED 方向时，不按线的颜色猜，先请教师确认。

### Input / Output Checklist（输入 / 输出检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开；教师确认后再连接 USB |
| 按钮 / 开关一侧接 GPIO 27，另一侧接 GND |
| 程序使用 `pinMode(alarmInputPin, INPUT_PULLUP)` |
| 按下通常读到 `LOW`，松开通常读到 `HIGH` |
| GPIO 23 接电阻，电阻接 LED 正极，LED 负极接 GND |
| 程序中的 `alarmInputPin` 是 27，`alarmLedPin` 是 23 |
| 本节只改异常条件，不改接线、不加状态保持 |

### Task 2（任务二：上传默认报警条件程序）

默认程序把“按钮按下”定义为异常。注意这一行：

```cpp
bool abnormalNow = (inputState == LOW);
```

它表示：如果 GPIO 27 读到 `LOW`，系统认为现在异常。

```cpp
const int alarmInputPin = 27;
const int alarmLedPin = 23;

void setup() {
  Serial.begin(9600);
  pinMode(alarmInputPin, INPUT_PULLUP);
  pinMode(alarmLedPin, OUTPUT);
}

void loop() {
  int inputState = digitalRead(alarmInputPin);
  bool abnormalNow = (inputState == LOW);  // 默认：按下代表异常

  if (abnormalNow) {
    digitalWrite(alarmLedPin, HIGH);
  } else {
    digitalWrite(alarmLedPin, LOW);
  }

  Serial.print("input=");
  if (inputState == LOW) {
    Serial.print("PRESSED");
  } else {
    Serial.print("RELEASED");
  }

  Serial.print(" alarm=");
  if (abnormalNow) {
    Serial.println("ON");
  } else {
    Serial.println("OFF");
  }

  delay(300);
}
```

上传后打开 Serial Monitor，确认速率是 `9600`。观察两件事：外接 LED 是否亮起，串口文字是否说明当前输入和报警状态。

### Task 3（任务三：先预测默认条件）

每次按下或松开前先写预测。按下时保持 2 秒，再观察 LED 和 Serial Monitor。

| 输入动作 | 程序通常读到 | 默认异常条件是否成立 | 我预测 LED | 实际 LED / 串口证据 |
| --- | --- | --- | --- | --- |
| 松开按钮 / 开关在正常侧 | `HIGH` | 是 / 否 | 亮 / 灭 |  |
| 按下按钮 / 开关在触发侧 | `LOW` | 是 / 否 | 亮 / 灭 |  |
| 再次松开 | `HIGH` | 是 / 否 | 亮 / 灭 |  |

如果松开后 LED 立刻关闭，说明本节是“当前异常反馈”，还不是“保持报警”。保持报警会在下一节出现。

### Task 4（任务四：只改变异常条件）

现在只改变一个变量：哪个输入状态算异常。

把这一行：

```cpp
bool abnormalNow = (inputState == LOW);
```

改成：

```cpp
bool abnormalNow = (inputState == HIGH);
```

其他代码、GPIO、LED 接线和 Serial Monitor 打印方式都不改。重新上传前先预测：现在是按下触发，还是松开触发？

| 异常条件版本 | 我预测哪个输入状态会触发 | 实际触发状态 | 预测是否正确 |
| --- | --- | --- | --- |
| `inputState == LOW` |  |  |  |
| `inputState == HIGH` |  |  |  |

如果使用的是开关，教师应把开关两侧分别贴上“正常侧”和“触发侧”。学生只需要理解：程序选择哪一侧作为异常，LED 就在哪一侧给出报警反馈。

本节只使用教师固定的一套输入语言。不要同时说“按下代表门开”“松开代表门开”“开关左边代表异常”等多个故事，否则学生会把物理动作和系统定义混在一起。

### Model（建模）

请画出本节报警触发规则：

```text
Input State → Alarm Condition → LED Feedback
```

再补全表格：

| 输入状态 | 异常条件 | 系统判断 | LED 反馈 |
| --- | --- | --- | --- |
| `LOW` | `inputState == LOW` |  |  |
| `HIGH` | `inputState == LOW` |  |  |
| `LOW` | `inputState == HIGH` |  |  |
| `HIGH` | `inputState == HIGH` |  |  |

用自己的话写一句：

```text
报警不是因为 LED 本身特殊，而是因为程序把 ________ 定义成了异常。
```

### Debug（调试）

如果 LED 行为不符合预测，不直接说“报警坏了”。按下面顺序检查：

```text
输入动作 → 程序读数 → 异常条件 → LED 输出链路
```

| 检查点 | 看什么 |
| --- | --- |
| 输入动作 | 按钮是否真的按下或松开，开关是否在教师标记的一侧 |
| 程序读数 | Serial Monitor 是否显示 `input=PRESSED` 或 `input=RELEASED` |
| 异常条件 | 代码里现在是 `inputState == LOW` 还是 `inputState == HIGH` |
| 上传结果 | 修改后是否重新 Upload 到正确开发板 |
| LED 输出链路 | GPIO 23、电阻、LED 方向和 GND 是否正确 |

改接线前先断开 USB。接好后请教师确认，再重新连接 USB、上传程序。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 设计一个“门开报警”的输入意义，并说明按下或松开哪个状态代表门开。
2. 让同伴只看你的异常条件行，预测 LED 在按下和松开时会怎样。
3. 解释为什么本节 LED 松开后会立刻关闭，而下一节可能不会。

挑战只改变异常条件的意义，不新增第二个按钮、传感器、蜂鸣器、屏幕、无线通信或 Raspberry Pi。

### Summary（总结）

请用自己的话完成三句话：

- 本节报警系统的输入设备是：____。
- 程序把 ________ 定义成异常时，LED 会亮。
- 如果只改变异常条件，改变的是：____。

最后再看一遍本节模型：

```text
Input State → Alarm Condition → LED Feedback
```

今天不是为了做真实安全设备，而是看见报警系统的第一步：系统先用规则定义“什么算异常”。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出按钮 / 开关是输入，LED 是报警反馈输出。
- 学生能解释“异常”由程序规则定义。
- 学生能说出本班固定输入设备的“正常侧 / 触发侧”或“按下 / 松开”含义。
- 学生能根据 `LOW` / `HIGH` 和异常条件预测 LED 亮灭。
- 学生能只改异常条件这一行并记录触发变化。
- 学生能画出 `Input State → Alarm Condition → LED Feedback`。

## What Not To Teach（不教学内容）

本节不讲：

- 状态保持和解除动作。
- 真实安防系统、多级警报或多传感器融合。
- 按钮去抖、完整上拉 / 下拉电路理论。
- 蜂鸣器默认接线、声音频率、长时间响铃或音量设计。
- 新传感器、屏幕、第二块 ESP32、ESP32 无线能力。
- 课堂 PC 作为学生建模对象、Raspberry Pi、机器学习、云服务或手机推送。
