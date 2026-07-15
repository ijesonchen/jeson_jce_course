# J5-M1-L2 Decide with a Threshold（用阈值做决定）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 智能灯怎样用阈值决定 LED 亮灭 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 阈值改变会改变触发时机 |
| 主要产出 | 阈值规则表、触发时机对比表、智能灯决策段模型 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 解释阈值是智能灯系统中的分界线。
2. 根据当前光线读数和阈值，预测 LED 会亮还是灭。
3. 只修改一个阈值数字，观察 LED 触发时机怎样改变。
4. 用表格表达 `Input Reading → Threshold Rule → LED Behavior`。
5. 当 LED 行为不符合预测时，先检查输入读数、阈值和输出链路。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M1-L1` 的 ESP32 + 光线输入固定配置。
- 使用教师已经预检好的外接 LED 作为阈值判断结果的可见输出。学生本节不新搭 LED 输出链路。
- 教师提前验证光线输入读数方向，并确定本节代码使用 `lightValue < threshold` 还是 `lightValue > threshold` 作为“太暗”的判断。
- 准备一个课堂默认阈值。建议教师根据课前正常室内光和遮挡读数选择一个中间值，而不是让学生现场猜。
- 准备两组可替换阈值，例如“较容易触发”和“较不容易触发”。本节只修改阈值数字，不改接线、不改比较方向。
- 准备备用 LED、电阻、跳线、光线模块或教师预搭建分压板、USB 数据线和 1–2 块备用 ESP32。

教师课前填写一张校准卡，并在课堂开始时贴到白板上：

| 项目 | 教师课前锁定值 |
| --- | --- |
| 正常室内光读数范围 |  |
| 遮挡读数范围 |  |
| 更暗时读数方向 | 变大 / 变小 |
| 比较方向 | `lightValue < threshold` / `lightValue > threshold` |
| 默认阈值 |  |
| 较容易触发阈值 |  |
| 较不容易触发阈值 |  |

本节的唯一新变量是阈值数字。LED 输出只是教师预检好的可见证据，不作为新的搭建任务。不要同时新增蜂鸣器、调光算法、无线通信、网页界面或第二块 ESP32。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 课堂统一光线模块，或教师预搭建固定光敏电阻分压电路 |
| 输入引脚 | GPIO 34 |
| 输入连接 | `3.3V → VCC`，`GND → GND`，`Signal / AO → GPIO 34` |
| 输出设备 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 观察证据 | Serial Monitor 显示 `lightValue`、`threshold` 和 LED 状态 |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

同一课堂统一使用一种 LED 限流电阻。观察输出时只看外接 LED，不把 ESP32 板载 LED 当成本节实验输出。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 光线输入 + LED 输出示例系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 读取输入并执行阈值规则 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 根 | 供电、上传、串口观察 |
| 光线模块或教师预搭建分压板 | 每组 1 个，每 5 组备用 1–2 个 | 输入设备 |
| LED | 每组 1 个，每 5 组备用 2–3 个 | 显示阈值判断结果 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每 5 组备用 1–2 个 | LED 限流 |
| Breadboard 和跳线 | 每组 1 套，每班备用 10–20 根跳线 | 固定输入和输出连接 |
| 遮挡纸片 | 每组 1 张 | 稳定改变光线 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复现输入读数 | 10 分钟 | 确认 L1 输入段仍可用 |
| 确认教师预检 LED 输出 | 10 分钟 | 明确 LED 只显示阈值判断结果 |
| 阈值规则演示 | 15 分钟 | 看见读数和阈值比较 |
| 预测与改阈值实验 | 30 分钟 | 只修改阈值并记录触发时机 |
| 建模与调试 | 15 分钟 | 完成阈值规则表和决策段模型 |
| 总结与小挑战 | 10 分钟 | 用阈值解释智能灯的决定 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`智能灯怎样用阈值决定 LED 亮灭？`

上一节课里，我们只看见环境光变成输入读数。今天加入一个分界线：如果读数到了“太暗”的一边，系统就让 LED 亮；如果还没到，LED 就灭。

### Micro Knowledge（微知识：阈值是一条分界线）

阈值像一条分界线，把输入读数分成两边。智能灯不会理解“舒服”或“不舒服”，它只比较数字和阈值。阈值放在哪里，会决定系统更早还是更晚开灯。本节只学习一个阈值，不讲多级阈值、自动校准或复杂控制算法。

本节不展开：滤波、平均值、PWM 调光、自动控制理论。

### Task 1（任务一：确认输入和输出链路）

输入链路沿用 L1：

```text
Real World Light Condition → Light Sensor → GPIO 34 Input Reading
```

本节新增一条输出链路：

```text
ESP32 GPIO 23 → 220Ω/330Ω Resistor → LED → GND
```

合起来是：

```text
Input Reading → Threshold Rule → LED Behavior
```

### Wiring Checklist（接线检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开；教师确认后再连接 USB |
| 光线模块 `Signal / AO` 接 GPIO 34，没有接 `DO` |
| 光线模块 `VCC` 接 ESP32 3V3，`GND` 接 ESP32 GND |
| GPIO 23 接电阻，电阻接 LED 正极，LED 负极接 GND |
| LED 方向经过教师确认 |
| 程序中的 `lightPin` 是 34，`ledPin` 是 23 |
| 本节只改 `threshold` 数字，不改比较方向和接线 |

### Task 2（任务二：上传智能灯阈值程序）

教师先说明本节固定方向：读数在什么情况下表示更暗。下面示例使用 `lightValue < threshold` 表示“太暗”。如果课堂固定接法相反，教师应在课前统一改成 `lightValue > threshold`，不要让学生现场维护两套方向。

```cpp
const int lightPin = 34;
const int ledPin = 23;

int threshold = 1800;  // 教师根据本课堂读数预先调整

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int lightValue = analogRead(lightPin);

  if (lightValue < threshold) {
    digitalWrite(ledPin, HIGH);
    Serial.print("light=");
    Serial.print(lightValue);
    Serial.print(" threshold=");
    Serial.print(threshold);
    Serial.println(" LED=ON");
  } else {
    digitalWrite(ledPin, LOW);
    Serial.print("light=");
    Serial.print(lightValue);
    Serial.print(" threshold=");
    Serial.print(threshold);
    Serial.println(" LED=OFF");
  }

  delay(300);
}
```

上传后打开 Serial Monitor，确认速率是 `9600`。观察三件事：当前 `lightValue` 是多少，当前 `threshold` 是多少，外接 LED 是亮还是灭。

如果教师使用相反方向，代码中比较符号会不同，但模型不变：输入读数被阈值分成触发和不触发两边。

### Task 3（任务三：先预测默认阈值的行为）

遮挡前先写预测。每次只改变光线，不改阈值。

| 环境状态 | 当前读数大概 | 当前阈值 | 我预测 LED | 实际 LED | 原因 |
| --- | --- | --- | --- | --- | --- |
| 正常室内光 |  |  | 亮 / 灭 |  |  |
| 半遮挡 |  |  | 亮 / 灭 |  |  |
| 纸片遮挡 |  |  | 亮 / 灭 |  |  |

如果实际 LED 和预测不同，先看读数是不是在阈值的另一边，再看 LED 接线。不要先改线或换传感器。

### Task 4（任务四：只移动阈值）

现在只改 `threshold` 这个数字。不要改 GPIO、比较方向、LED 接线或光线模块。

教师给出两个可用阈值：

| 阈值版本 | 教师校准卡数字 | 预测触发时机 |
| --- | --- | --- |
| 默认阈值 |  |  |
| 较容易触发 |  |  |
| 较不容易触发 |  |  |

每次改阈值前先预测：LED 会更早亮，还是更晚亮？

| 阈值版本 | 我预测触发时机会怎样变 | 哪种环境下 LED 开始亮 | 预测是否正确 |
| --- | --- | --- | --- |
| 默认阈值 | 作为基准 |  |  |
| 较容易触发 |  |  |  |
| 较不容易触发 |  |  |  |

如果课堂固定接法中“更暗”对应读数变大，教师应把“较容易触发”和“较不容易触发”的方向讲清楚。学生只需要理解：阈值移动会改变触发边界。

### Model（建模）

请画出本节模型：

```text
Input Reading → Compare with Threshold → LED On / Off
```

再完成阈值规则表：

| 读数和阈值的关系 | 系统判断 | LED 行为 |
| --- | --- | --- |
| 读数在“太暗”的一边 | 触发 | 亮 |
| 读数在“还不暗”的一边 | 不触发 | 灭 |

用自己的话补全：

```text
阈值越放在 ________，LED 越容易 / 越不容易亮。
我判断的证据是：________。
```

### Debug（调试）

如果 LED 行为不符合预测，按下面顺序检查：

```text
输入读数 → 阈值数字 → 比较方向 → LED 输出链路
```

| 检查点 | 看什么 |
| --- | --- |
| 输入读数 | Serial Monitor 里的 `lightValue` 是否随遮挡变化 |
| 阈值数字 | `threshold` 是否改成了本轮要测试的数字 |
| 比较方向 | 教师固定的“太暗”方向是否和代码里的 `<` 或 `>` 一致 |
| 上传结果 | 是否重新上传了修改后的程序 |
| LED 输出链路 | GPIO 23、电阻、LED 方向和 GND 是否正确 |

改接线前先断开 USB。接好后请教师确认，再重新连接 USB、上传程序。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 为教室当前环境选择一个“刚好暗一点才亮”的阈值，并说明理由。
2. 让同伴只看你的阈值规则表，预测 LED 在三种环境下会怎样。
3. 解释阈值太容易触发和太不容易触发分别会带来什么问题。

挑战只改变阈值数字，不新增闪烁模式、蜂鸣器、屏幕、无线通信或 Raspberry Pi。

### Summary（总结）

请用自己的话完成三句话：

- 本节的输入读数来自：____。
- 阈值的作用是：____。
- 只改变阈值时，LED 触发时机会：____。

最后再看一遍本节模型：

```text
Input Reading → Threshold Rule → LED Behavior
```

今天不是为了写复杂自动灯程序，而是看见智能灯的决定来自一个清楚的阈值规则。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能解释阈值是分界线。
- 学生能根据读数和阈值预测 LED 亮灭。
- 学生能只改阈值数字并记录触发时机变化。
- 学生能画出 `Input Reading → Threshold Rule → LED Behavior`。
- 学生遇到异常时先检查输入读数、阈值、比较方向和 LED 输出链路。

## What Not To Teach（不教学内容）

本节不讲：

- 光敏电阻材料原理和 ADC 完整机制。
- 滤波、平均值、多级阈值或自动校准。
- PWM 调光、闪烁模式或复杂照明算法。
- 新传感器、蜂鸣器、舵机、屏幕或第二块 ESP32。
- ESP32 无线能力、网页界面、课堂 PC 作为学生建模对象、Raspberry Pi、机器学习或云服务。
