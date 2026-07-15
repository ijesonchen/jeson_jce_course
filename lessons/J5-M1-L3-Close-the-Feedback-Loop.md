# J5-M1-L3 Close the Feedback Loop（闭合反馈回路）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | LED 输出怎样成为下一次观察和预测的反馈 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 输出结果作为反馈证据 |
| 主要产出 | 闭环系统图、反馈观察表、一次分段定位说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 把智能灯系统表达成 `Real World → Information → Input → Transform → Output → Feedback → Real World`。
2. 说明 LED 亮灭不只是输出结果，也会成为人观察系统状态的反馈。
3. 在固定输入接法、固定阈值和固定输出规则下，预测 LED 反馈会怎样变化。
4. 当预测失败时，沿输入、阈值规则、输出和反馈分段定位。
5. 解释为什么 J5 的系统课不只是把 L1 输入和 L2 阈值相加。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M1-L2` 的 ESP32 + 光线输入 + LED 输出固定系统。
- 教师提前锁定本节阈值数字和比较方向。学生本节不再调整阈值。
- 确认 Serial Monitor 能显示光线读数、阈值数字和 LED 状态，外接 LED 能按阈值规则亮灭。
- 沿用 L2 教师校准卡：正常室内光读数范围、遮挡读数范围、更暗方向、比较方向和固定阈值都已写好。
- 调整实物摆放，让 LED 的光不要直接照回光线传感器。默认先观察“人看见 LED 状态”这一类反馈。
- 准备遮挡纸片、教师确认的光源和反馈观察表。
- 准备备用 LED、电阻、跳线、光线模块或教师预搭建分压板、USB 数据线和 1–2 块备用 ESP32。

本节固定输入、阈值和输出规则。不要把 L3 写成重新调传感器、重新找阈值或新增输出模式的综合复习课。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 课堂统一光线模块，或教师预搭建固定光敏电阻分压电路 |
| 输入引脚 | GPIO 34 |
| 输入连接 | `3.3V → VCC`，`GND → GND`，`Signal / AO → GPIO 34` |
| 阈值规则 | 沿用教师在 L2 后确认的固定阈值和比较方向 |
| 输出设备 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 观察证据 | LED 亮灭和 Serial Monitor 中的读数 / 阈值 / LED 状态 |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

Raspberry Pi、无线通信、网页界面和云服务不进入本节。反馈模型使用同一套 ESP32 小系统完成。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 光线输入 + LED 输出系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 运行固定智能灯程序 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 根 | 供电、上传、串口观察 |
| 光线模块或教师预搭建分压板 | 每组 1 个，每 5 组备用 1–2 个 | 输入设备 |
| LED | 每组 1 个，每 5 组备用 2–3 个 | 可见输出和反馈证据 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每 5 组备用 1–2 个 | LED 限流 |
| Breadboard 和跳线 | 每组 1 套，每班备用 10–20 根跳线 | 固定输入输出连接 |
| 遮挡纸片 | 每组 1 张 | 稳定改变环境光 |
| 反馈观察表 | 每人或每组 1 张 | 记录预测、输出和反馈解释 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 恢复固定智能灯 | 10 分钟 | 确认 L2 系统可用，但不再改阈值 |
| 引入反馈问题 | 10 分钟 | 区分输出结果和反馈证据 |
| 固定系统预测实验 | 25 分钟 | 用同一规则观察 LED 反馈 |
| 闭环建模 | 20 分钟 | 完成 `Real World → Information → Input → Transform → Output → Feedback → Real World` |
| 分段定位 | 15 分钟 | 用闭环图解释预测失败 |
| 总结与小挑战 | 10 分钟 | 迁移反馈模型，不堆功能 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`LED 输出怎样成为下一次观察和预测的反馈？`

L1 只看输入读数，L2 只看阈值决定。今天把它们合成一个小系统：环境光进入系统，阈值规则决定 LED，LED 亮灭又让人看见系统当前判断，并影响下一次预测。

### Micro Knowledge（微知识：反馈不是多一个零件）

反馈（Feedback）不是一定要新增一个传感器或新平台。只要输出结果能被人或环境再次观察，它就可以成为反馈。LED 亮了，人知道系统判断“现在太暗”；LED 灭了，人知道系统判断“现在还不暗”。本节先观察这种可见反馈，不把课程扩展成自动控制理论。

本节不展开：闭环控制算法、PID、自动调光、机器学习或商业智能灯设计。

### Task 1（任务一：恢复固定智能灯）

先恢复 L2 的系统，但不要改阈值。本节的程序由教师确认后固定。

下面示例沿用 L2 的结构。教师应确保比较方向和课堂传感器方向一致。

```cpp
const int lightPin = 34;
const int ledPin = 23;

int threshold = 1800;  // 本节固定，不再由学生调整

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

如果课堂固定接法中“更暗”对应读数变大，教师课前统一把比较方向改好。学生本节只使用这套固定程序。

### Fixed System Checklist（固定系统检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 光线输入仍接 GPIO 34 |
| 外接 LED 仍接 GPIO 23、电阻和 GND |
| 教师已确认阈值数字和比较方向 |
| L2 教师校准卡仍贴在白板或学生记录页上 |
| 本节不修改 `threshold` |
| 本节不修改 LED 输出规则 |
| LED 没有直接照回传感器窗口 |
| Serial Monitor 可以看到读数和 LED 状态 |

### Task 2（任务二：预测同一系统的反馈）

每次改变环境光前，先预测三件事：

1. 输入读数会到阈值哪一边。
2. LED 会亮还是灭。
3. 人看见 LED 后，会认为系统当前判断是什么。

| 环境动作 | 我预测读数在阈值哪一边 | 我预测 LED | 实际 LED | LED 给人的反馈是什么 |
| --- | --- | --- | --- | --- |
| 正常室内光 |  | 亮 / 灭 |  |  |
| 半遮挡传感器 |  | 亮 / 灭 |  |  |
| 纸片完全遮挡 |  | 亮 / 灭 |  |  |
| 解除遮挡 |  | 亮 / 灭 |  |  |

观察时不要改阈值。如果预测失败，先把失败记录下来，后面用系统图定位。

### Task 3（任务三：把输出写成反馈）

同一个 LED 状态可以从两个角度理解：

| 角度 | 问的问题 | 例子 |
| --- | --- | --- |
| Output | 系统做了什么 | LED 亮了 |
| Feedback | 这个结果让人或系统知道什么 | 人知道系统判断“太暗” |

请补全表格：

| LED 状态 | 它作为 Output 是什么 | 它作为 Feedback 告诉我们什么 | 下一次我会预测什么 |
| --- | --- | --- | --- |
| LED 亮 |  |  |  |
| LED 灭 |  |  |  |

本节默认反馈是“人看见 LED 状态”。如果 LED 直接照到传感器，读数可能被 LED 光影响，系统会变得难解释。默认摆放时让 LED 和传感器分开，先保持模型清楚。

### Model（建模：闭环系统图）

请把今天的系统画成闭环：

```text
Real World Light Condition
  ↓
Light Sensor Input
  ↓
Threshold Rule
  ↓
LED Output
  ↓
Visible Feedback
  ↓
Next Prediction / Next Real World Observation
```

再用中文补全：

| 系统段 | 本系统里的具体对象 |
| --- | --- |
| Real World |  |
| Information |  |
| Input |  |
| Transform |  |
| Output |  |
| Feedback |  |

J5 的重点是这张图。系统可以很小，但关系必须清楚。

### Task 4（任务四：用闭环图定位一次预测失败）

选择一次预测失败或教师给出的异常现象。不要立刻改代码或重接线，先判断可能在哪一段。

| 现象 | 可能段落 | 我需要的证据 |
| --- | --- | --- |
| 遮挡后 LED 没亮 | Input / Transform / Output | 读数有没有过阈值，LED 接线是否正常 |
| LED 亮了但同伴以为系统坏了 | Feedback | 是否说明 LED 亮代表系统判断“太暗” |
| Serial Monitor 显示触发，但 LED 不亮 | Output | GPIO 23、电阻、LED 方向和 GND |
| LED 反复亮灭 | Input / Feedback | 读数是否在阈值附近跳动，LED 是否照回传感器 |

记录一次定位过程：

| 步骤 | 我检查哪一段 | 看到什么证据 | 我的结论 |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |

最后写一句：

```text
这次预测失败最可能发生在 ________ 段，因为 ________。
```

### Debug（调试）

本节调试不以“赶快修好”为第一目标，而是先把问题放回闭环图。

| 检查段 | 看什么 |
| --- | --- |
| Real World | 是否真的改变了传感器处的光线 |
| Input | Serial Monitor 的 `lightValue` 是否随环境变化 |
| Transform | 固定阈值和比较方向是否仍是教师确认版本 |
| Output | GPIO 23、电阻、LED 方向和 GND 是否正确 |
| Feedback | 学生是否能说出 LED 状态告诉人什么 |

改接线前先断开 USB。接好后请教师确认，再重新连接 USB。不要通过临时改阈值掩盖本节要分析的问题。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 删除 Serial Monitor 里的 LED 状态文字，只保留 LED 灯本身。说明反馈是否还清楚。
2. 用闭环图解释为什么 LED 如果照回传感器，系统可能出现反复亮灭。
3. 把同一闭环模型迁移到“太吵就提醒”或“门开就提醒”，只换输入和输出名称，不新增硬件。

挑战优先解释反馈和定位问题，不新增闪烁模式、蜂鸣器、屏幕、无线通信或 Raspberry Pi。

### Summary（总结）

请用自己的话完成四句话：

- 本系统的输入是：____。
- 本系统的转换规则是：____。
- 本系统的输出是：____。
- 这个输出成为反馈，是因为：____。

最后再看一遍本节模型：

```text
Real World → Information → Input → Transform → Output → Feedback → Real World
```

今天不是为了做更复杂的智能灯，而是看见一个小系统怎样闭合：环境进入系统，系统做决定，输出被观察，观察结果帮助下一次预测和定位。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能画出完整闭环系统图。
- 学生能解释 LED 亮灭作为输出和作为反馈的区别。
- 学生能在固定阈值下预测 LED 反馈。
- 学生能把一次预测失败定位到输入、转换、输出或反馈中的一段。
- 学生不会把 L3 扩展成重新调阈值、加入新硬件或升级平台。

## What Not To Teach（不教学内容）

本节不讲：

- 重新寻找阈值或比较不同传感器方向。
- PWM 调光、闪烁模式、蜂鸣器、屏幕或第二块 ESP32。
- 自动控制理论、PID、机器学习或商业智能照明算法。
- ESP32 无线能力、网页界面、课堂 PC 作为学生建模对象、Raspberry Pi、云服务或复杂 UI。
