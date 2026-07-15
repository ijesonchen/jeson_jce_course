# J3-EX-M1-L1 X Axis Becomes a Direction（X 轴变成方向）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 摇杆的一个数字怎样变成左 / 右方向标签 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | X 轴输入读数经过规则区间后变成方向标签 |
| 主要产出 | X 轴方向映射表、预测记录、简化输入转换图 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

本节是 `J3-EX-M1 Joystick Universe` 的第一节探索课。它只取摇杆的 X 轴，不做完整二维坐标，也不做游戏界面。默认评估只要求学生把明显向左和明显向右的读数解释成方向标签；中间位置只作为教师稳定观察或扩展。

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出摇杆 X 轴是输入，Serial Monitor 里的方向文字是观察到的反馈。
2. 说明程序不是直接“知道左和右”，而是先读到一个数字。
3. 在推动摇杆前，预测 X 轴读数和 `LEFT / RIGHT` 标签会怎样变化。
4. 用表格表达 `X Reading → Direction Rule → Direction Label`。
5. 当方向标签不符合预期时，沿输入读数、规则区间和串口输出检查。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 确认 Arduino IDE、开发板驱动、上传程序和 Serial Monitor（串口监视器）可用。
- 准备一套可工作的 ESP32 + 双轴摇杆模块示例系统。
- 教师课前固定并验证 ADC 引脚，本节默认使用 GPIO 34 读取 X 轴。
- 教师课前确认本班摇杆的 X 轴方向：示例代码默认“向左读数变小，向右读数变大”。如果实际方向相反，教师课前只交换 `LEFT` / `RIGHT` 标签，不在课堂上让学生临时排查。
- 教师课前填写 X 轴校准卡，锁定本班 `leftLimit` 和 `rightLimit`；课堂不让学生把示例数字 `1500 / 2600` 当成通用答案。
- 准备备用摇杆模块、USB 数据线、跳线和 1–2 块备用 ESP32。
- 本节只使用 USB 给 ESP32 供电，不使用独立电池、电源模块或高电压供电。

教师课前填写并展示 X 轴校准卡：

| 项目 | 教师课前锁定值 |
| --- | --- |
| 中间位置读数范围 |  |
| 明显向左读数范围 |  |
| 明显向右读数范围 |  |
| 本班方向是否与示例相同 | 相同 / 左右相反 |
| `leftLimit` |  |
| `rightLimit` |  |
| 本节默认评估方向 | `LEFT / RIGHT` |

若学生对连续读数和方向标签同时理解困难，本节按 Mission 删减规则只保留左右方向；中间位置只作为“没有明显向左或向右”的教师观察，不作为默认评估项。Y 轴、按键、LED 和完整四方向映射都后移。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 双轴按键摇杆模块 |
| 本节使用轴 | X 轴 |
| 输入引脚 | GPIO 34 |
| 连接方式 | `VCC → ESP32 3V3`，`GND → ESP32 GND`，`VRx / X / HOR → GPIO 34` |
| 不接入 | `VRy / Y / VER` 和 `SW` 默认不接入本节学生实验 |
| 观察证据 | Arduino IDE Serial Monitor，固定 `9600` |
| 默认输出 | Serial Monitor 中的 `LEFT / CENTER / RIGHT` 文字标签 |

摇杆模块必须使用 3.3V 供电，避免把 5V 信号送入 ESP32 ADC 引脚。看不清模块引脚标注时，不按线的颜色猜，先请教师确认。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 读取 X 轴输入并执行方向规则 |
| 双轴摇杆模块 | 每组 1 个，每班备用 1–2 个 | 提供可左右推动的输入读数 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 根 | 供电、上传程序、串口观察 |
| 公对母或公对公跳线 | 每组 3 根，每班备用 10–20 根 | 连接 3V3、GND、GPIO 34 |

Serial Monitor 是本节唯一观察窗口。它只用于显示 ESP32 通过 USB 发来的文字，不引入 PC 端程序、网页、图形界面或游戏界面。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见推摇杆时 X 数字变化 |
| 固定接法说明 | 10 分钟 | 明确 3V3、GND、GPIO 34 和只用 X 轴 |
| 上传读数程序 | 15 分钟 | 在 Serial Monitor 中观察原始 X 读数 |
| 预测与方向规则 | 25 分钟 | 用区间把 X 读数解释成左 / 中 / 右 |
| 建模与调试 | 20 分钟 | 完成映射表并沿输入、规则、输出检查 |
| 总结与小挑战 | 10 分钟 | 用自己的话说明数字如何变成方向 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`摇杆的一个数字怎样变成左 / 右方向标签？`

摇杆不会直接告诉程序“我在左边”。程序先读到一个 X 轴数字，再用规则把这个数字解释成方向。今天只看这一条链路：

```text
Hand Pushes Joystick → X Reading → Direction Rule → Direction Label
```

### Micro Knowledge（微知识：方向标签来自规则区间）

摇杆在中间时，X 轴读数通常会在一个中间范围附近跳动；向一边推动时，读数会明显离开这个范围。方向标签不是传感器自己给出的，它是程序按照规则区间写出来的结果。我们会把低读数、中间读数、高读数分别解释成 `LEFT`、`CENTER`、`RIGHT`。本节不展开 ADC 原理、摇杆内部结构或完整二维坐标。

### Task 1（任务一：认识固定输入链路）

本节只使用 X 轴：

```text
Joystick VRx / X / HOR → ESP32 GPIO 34
Joystick VCC → ESP32 3V3
Joystick GND → ESP32 GND
```

接线前先断开 USB。教师确认连接后，再连接 USB、上传程序。不要接 `VRy / Y / VER`，也不要接 `SW` 按键。

### Input Checklist（输入检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开；教师确认后再连接 USB |
| 摇杆模块 `VCC` 接 ESP32 `3V3`，不是 `5V` |
| 摇杆模块 `GND` 接 ESP32 `GND` |
| 摇杆模块 `VRx / X / HOR` 接 GPIO 34 |
| `VRy / Y / VER` 和 `SW` 本节没有接入 |
| 程序中的 `joyXPin` 是 GPIO 34 |
| Serial Monitor 速率是 `9600` |
| 本节不使用 LED、OLED、网页、无线或游戏界面 |

### Task 2（任务二：先只观察X-axis Number）

先上传最小读数程序。重点是这一行：

```cpp
int xValue = analogRead(joyXPin);
```

它表示：从 GPIO 34 读取摇杆 X 轴输入值。

```cpp
const int joyXPin = 34;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int xValue = analogRead(joyXPin);
  Serial.print("X=");
  Serial.println(xValue);
  delay(200);
}
```

打开 Serial Monitor，确认速率是 `9600`。保持摇杆在中间，记录 3 个读数；再向左、向右推动，分别记录 3 个读数。

| 摇杆位置 | 我预测 X 读数会怎样 | 我看到的 3 个读数 | 我的发现 |
| --- | --- | --- | --- |
| 中间 | 作为基准 |  |  |
| 向左推到底附近 |  |  |  |
| 向右推到底附近 |  |  |  |

如果向左和向右的读数方向与同伴不同，先不要改线。请教师确认你们是否使用同一模块方向和同一 `VRx / X / HOR` 引脚。

### Task 3（任务三：把数字分成方向区间）

现在把 X 轴数字解释成方向。主线规则只判断明显 `LEFT` 和明显 `RIGHT`；中间范围只是教师用来确认摇杆回弹稳定，不作为学生默认评估。

| X 轴读数范围 | 方向标签 |
| --- | --- |
| 小于 `1500` | `LEFT` |
| 大于 `2600` | `RIGHT` |

`1500` 和 `2600` 不是神秘答案，它们只是本节的固定规则边界。教师必须根据课前 X 轴校准卡微调它们。学生本节只需要理解：读数进入左侧或右侧区间时，方向标签才出现。

先写预测：

| 摇杆位置 | 预测方向标签 | 实际方向标签 | 如果不同，我先检查 |
| --- | --- | --- | --- |
| 向左 |  |  |  |
| 向右 |  |  |  |

中间位置由教师用校准卡确认是否稳定；如果课堂时间充足，才把中间作为扩展观察。

### Task 4（任务四：上传方向标签程序）

如果本班摇杆方向已经由教师确认，可以使用下面程序。它默认向左时读数较小，向右时读数较大。

```cpp
const int joyXPin = 34;

const int leftLimit = 1500;
const int rightLimit = 2600;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int xValue = analogRead(joyXPin);
  const char* direction = "CENTER";  // 中间只是稳定区观察，不作为默认评估重点

  if (xValue < leftLimit) {
    direction = "LEFT";
  } else if (xValue > rightLimit) {
    direction = "RIGHT";
  }

  Serial.print("X=");
  Serial.print(xValue);
  Serial.print(" direction=");
  Serial.println(direction);

  delay(200);
}
```

上传后，慢慢把摇杆推向左和右。不要快速转圈，也不要同时测试 Y 轴。每次停 1 秒，让数字和标签稳定下来再记录。中间位置只用于教师确认摇杆回弹和中心区间是否稳定。

### Model（建模）

请把今天的模型写成一张表：

| 系统部分 | 本节发生了什么 |
| --- | --- |
| 真实世界动作 | 手把摇杆明显向左或向右推动 |
| 输入读数 | ESP32 从 GPIO 34 读到 X 轴数字 |
| 转换规则 | 程序用两个界限判断左侧区间和右侧区间 |
| 可观察反馈 | Serial Monitor 显示 `LEFT / RIGHT`；`CENTER` 只作为教师稳定观察 |

再画出一条简化链路：

```text
X Reading → Direction Rule → Direction Label
```

本节的重点不是“摇杆很好玩”，而是看见：同一个输入数字经过规则解释后，才变成系统可以使用的方向标签。

### Debug（调试）

如果方向标签没有按预期变化，不直接说“摇杆坏了”。按下面顺序检查：

| 检查点 | 看什么 |
| --- | --- |
| 输入动作 | 是否真的只在左右方向推动，没有斜向推动 |
| 输入读数 | Serial Monitor 里的 `X=` 数字是否随左右推动变化 |
| 连接 | `VRx / X / HOR` 是否接 GPIO 34，`VCC` 是否接 3V3，`GND` 是否接 GND |
| 规则区间 | `leftLimit` 和 `rightLimit` 是否把中间读数包在中间 |
| 方向标签 | 本班摇杆是否方向相反，需要教师课前交换 `LEFT` / `RIGHT` |
| 观察窗口 | Serial Monitor 是否打开，速率是否是 `9600` |

如果中间位置在 `LEFT` 和 `RIGHT` 之间来回跳，先把中心区间放宽一点，例如降低 `leftLimit` 或提高 `rightLimit`。改接线前先断开 USB，并请教师确认。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 把中心区间调宽，让摇杆回到中间时更稳定。
2. 把标签改成中文拼音，例如 `ZUO / ZHONG / YOU`，观察规则是否没变。
3. 设计一张新的方向规则表，让同伴只看表预测标签。

挑战只改变规则区间或文字标签，不新增 LED、OLED、蜂鸣器、网页、无线通信、PC 程序、游戏界面或 Y 轴完整坐标。

### Summary（总结）

请用自己的话完成三句话：

- 本节的输入读数来自：____。
- 程序用 `leftLimit` 和 `rightLimit` 判断明显的方向，默认评估的两个标签是：____。
- 方向标签改变，是因为：____。

最后再看一遍本节模型：

```text
Hand Pushes Joystick → X Reading → Direction Rule → Direction Label
```

今天不是为了制作游戏控制器，也不是为了讲完整摇杆模块。今天只看见一件事：程序可以把一个输入数字解释成有意义的方向。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出摇杆 X 轴是输入，Serial Monitor 文字是观察证据。
- 学生能引用教师 X 轴校准卡中的 `leftLimit` 和 `rightLimit`。
- 学生能在推动摇杆前预测 X 轴读数和 `LEFT / RIGHT` 标签变化。
- 学生能完成 `LEFT / RIGHT` 两行方向映射表；`CENTER` 只作为稳定观察或扩展。
- 学生能解释方向标签来自规则区间，不是摇杆模块直接给出的。
- 学生遇到异常时能先检查输入读数、规则区间和串口输出。

## What Not To Teach（不教学内容）

本节不讲：

- 完整二维坐标系统。
- Y 轴、摇杆按键或四方向完整映射。
- LED、OLED、蜂鸣器、舵机或其他输出器件。
- PC 端程序、网页、无线通信或游戏 UI。
- ESP32 ADC 完整原理。
- 摇杆内部机械结构。
- 校准算法、滤波算法或复杂数据结构。
