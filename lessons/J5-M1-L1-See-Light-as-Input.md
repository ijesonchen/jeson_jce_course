# J5-M1-L1 See Light as Input（把光线看作输入）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 智能灯系统怎样先读到环境光 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 环境光变化成为系统输入读数 |
| 主要产出 | 环境光输入记录表、智能灯输入段模型、一次预测说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出光线传感器是智能灯系统的输入设备。
2. 区分真实环境光和 ESP32 读到的输入数字。
3. 在遮挡或照亮传感器前，预测读数会怎样变化。
4. 记录明亮、半遮挡、遮挡三种环境状态下的输入读数。
5. 画出 `Real World Light Condition → Light Sensor → Input Reading`。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M1 Smart Light` 的 ESP32 + 光线输入硬件契约。
- 确认 Arduino IDE、Board / Port、上传程序和 Serial Monitor 可用。
- 准备一套可工作的 ESP32 + 光线输入示例系统。
- 确认本节固定接法下，遮挡传感器时读数通常变大还是变小，并把课堂统一方向写在白板上。
- 准备遮挡纸片、教师确认的手电筒或台灯。光源只照传感器窗口，不照人眼。
- 准备备用光线模块或教师预搭建光敏分压板、跳线、USB 数据线和 1–2 块备用 ESP32。

本节只观察输入读数。不调整阈值，不控制 LED，不新增输出规则，不启用无线通信。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 课堂统一光线模块，或教师预搭建固定光敏电阻分压电路 |
| 输入引脚 | GPIO 34 |
| 连接方式 | `3.3V → VCC`，`GND → GND`，`Signal / AO → GPIO 34` |
| 观察证据 | Arduino IDE Serial Monitor，固定 `9600` |
| 输出设备 | 无；本节不控制 LED，不把 LED 作为学生观察目标 |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

如果光线模块同时有 `AO` 和 `DO`，本节只使用 `AO` 或标为 `Signal` 的模拟输出端。不要把数字输出端、模块电位器或比较阈值引入本节。

教师若为了 L2 节省课堂时间，可以在同一块面包板上预留 LED 接线，但这只属于课前过渡准备。本节学生不调试 LED，也不把 LED 写进本节模型。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 光线输入示例系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 读取光线输入 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 根 | 供电、上传、串口观察 |
| 光线模块或教师预搭建分压板 | 每组 1 个，每 5 组备用 1–2 个 | 把环境光变成输入读数 |
| Breadboard 和跳线 | 每组 1 套，每班备用 10–20 根跳线 | 固定输入连接 |
| 遮挡纸片 | 每组 1 张 | 稳定改变传感器接收到的光 |
| 手电筒或台灯 | 每班备用 5–10 个 | 教师确认后照亮传感器窗口 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见“自动灯”先要知道环境明暗 |
| 固定输入链路确认 | 15 分钟 | 明确 GPIO 34、Signal、3.3V、GND |
| 上传输入读数程序 | 15 分钟 | 让 Serial Monitor 显示光线读数 |
| 预测与实验 | 25 分钟 | 改变环境光并记录读数 |
| 建模与调试 | 15 分钟 | 完成智能灯输入段模型 |
| 总结与小挑战 | 10 分钟 | 用输入模型解释智能灯的第一步 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`智能灯系统怎样先读到环境光？`

一盏自动灯不会真的“看见房间”。它需要一个输入设备，把环境光变成 ESP32 可以读取的数字。今天只研究这一步。

### Micro Knowledge（微知识：环境光不是输入读数）

环境光是真实世界里的明暗变化。输入读数是 ESP32 从传感器引脚读到的数字。传感器站在中间，把真实世界的光变化变成系统可以处理的信息。智能灯后面会用这个数字做决定，但本节先不做决定。

本节不展开：光敏材料原理、ADC 完整机制、电压分压推导、阈值自动控制。

### Task 1（任务一：认识智能灯的输入段）

本节使用固定连接：

```text
Light Sensor Signal / AO → ESP32 GPIO 34
Light Sensor VCC → ESP32 3V3
Light Sensor GND → ESP32 GND
```

接线和改线前先断开 USB。GPIO 34 在 ESP32 的 `ANALOG IN` 区域，`3V3` 和 `GND` 在 `POWER` 区域。光线模块上的模拟输出可能写成 `S`、`Signal` 或 `AO`，只接这个模拟输出端；如果模块上还有 `DO`，本节不要接 `DO`。

本节模型先写成：

```text
Real World Light Condition → Light Sensor → GPIO 34 Input Reading
```

请先圈出模型里的输入设备：____。

### Input Checklist（输入检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开；教师确认后再连接 USB |
| 使用课堂统一光线模块或教师预搭建分压板 |
| `Signal / AO` 接到 GPIO 34，没有接 `DO` |
| `VCC` 接到 ESP32 的 3V3 |
| `GND` 接到 ESP32 的 GND |
| 程序中的 `lightPin` 是 GPIO 34 |
| Serial Monitor 速率是 `9600` |
| 本节不控制 LED，不调整阈值 |

### Task 2（任务二：上传输入读数程序）

今天只读取一个输入值。重点是这一行：

```cpp
int lightValue = analogRead(lightPin);
```

它表示：从 GPIO 34 读取光线输入。

```cpp
const int lightPin = 34;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int lightValue = analogRead(lightPin);
  Serial.println(lightValue);
  delay(300);
}
```

教师确认接线后，再连接 USB、上传程序、打开 Serial Monitor。确认速率是 `9600`。如果能看到一串不断更新的数字，就说明系统正在给我们输入证据。

如果没有数字，先检查 Serial Monitor、Board / Port 和程序上传，不急着判断传感器坏了。

### Task 3（任务三：先预测，再改变环境光）

在遮挡或照亮传感器前，先写预测。每次改变后保持 2–3 秒，再记录 3 个读数。

| 环境状态 | 我预测读数会怎样变 | 我看到的 3 个读数 | 我的发现 |
| --- | --- | --- | --- |
| 正常室内光 | 作为基准 |  |  |
| 半遮挡传感器 |  |  |  |
| 纸片完全遮挡 |  |  |  |
| 教师光源照亮传感器 |  |  |  |

读数可能小幅跳动。先记录大概范围，不要求每个数字完全一样。教师提供或确认的光源只照传感器窗口，不照人眼。

### Task 4（任务四：写出本节固定方向）

根据你的实验结果，完成下面两句话：

```text
在本节固定接法中，传感器被遮挡时，读数通常会 ________。
在本节固定接法中，传感器被照亮时，读数通常会 ________。
```

如果你的方向和同伴不同，先检查是否使用同一模块、同一 GPIO 34 和同一接法。不要在本节比较不同模块或不同分压方向。

### Model（建模）

请画出智能灯的输入段：

```text
Real World Light Condition → Light Sensor → Input Reading
```

再补全表格：

| 系统部分 | 本节发生了什么 |
| --- | --- |
| Real World | 光线变亮、变暗或被遮挡 |
| Input Device |  |
| Input Reading |  |
| Program Evidence |  |

本节只建立智能灯系统的第一段。下一节才会把这个读数交给阈值规则。

### Debug（调试）

如果读数没有按预期变化，不直接说“程序坏了”或“传感器坏了”。按下面顺序检查：

| 检查点 | 看什么 |
| --- | --- |
| 环境光 | 是否真的挡住或照亮了传感器窗口 |
| 输入设备 | 是否使用课堂统一光线模块或教师预搭建分压板 |
| 连接 | `Signal / AO` 是否接 GPIO 34，`VCC` 是否接 3V3，`GND` 是否接 GND |
| 程序读取 | `lightPin` 是否是 GPIO 34，是否使用 `analogRead(lightPin)` |
| 观察证据 | Serial Monitor 是否打开，速率是否是 `9600` |

改接线前先断开 USB。接好后请教师确认，再重新连接 USB。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 找到教室里两个明暗不同的位置，各记录 3 个读数。
2. 只用遮挡纸片做出“亮、半遮挡、暗”三个读数区间。
3. 向同伴解释：为什么本节说“环境光变成了输入读数”，而不是“ESP32 看见了房间”。

挑战只改变环境光，不新增 LED 规则、蜂鸣器、屏幕、无线通信或 Raspberry Pi。

### Summary（总结）

请用自己的话完成三句话：

- 智能灯的输入设备是：____。
- ESP32 通过 ____ 引脚读取光线变化。
- 环境光进入系统后，先表现为：____。

最后再看一遍本节模型：

```text
Real World Light Condition → Light Sensor → Input Reading
```

今天不是为了学会某个传感器，也不是为了完成自动灯。今天只看见智能灯系统的第一步：环境光先变成系统可读的输入证据。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出光线传感器是输入设备。
- 学生能区分环境光和 ESP32 读数。
- 学生能在遮挡或照亮前预测读数变化。
- 学生能完成至少三种环境状态的读数记录。
- 学生能画出 `Real World Light Condition → Light Sensor → Input Reading`。

## What Not To Teach（不教学内容）

本节不讲：

- 光敏电阻材料原理。
- ADC 完整机制。
- 电压分压推导。
- 阈值自动控制和 LED 输出规则。
- 滤波、平均值和复杂稳定策略。
- 不同模块、不同阻值或不同分压方向比较。
- ESP32 无线能力、网页界面、课堂 PC 作为学生建模对象、Raspberry Pi、机器学习或云服务。
