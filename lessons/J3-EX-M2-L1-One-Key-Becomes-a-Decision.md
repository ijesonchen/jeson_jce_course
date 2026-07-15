# J3-EX-M2-L1 One Key Becomes a Decision（一个按键变成决定）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 一个按键怎样经过规则判断变成正确 / 错误决定 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 单个按键输入经过目标键规则后产生两种反馈 |
| 主要产出 | 按键决策表、预测记录、简化输入转换图 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

本节是 `J3-EX-M2 Password Gate` 的第一节探索课。它只做一个按键的正确 / 错误判断，不做多位密码、不做真实门锁、不接舵机，也不讲安全系统。默认目标是让学生看见：

```text
Key Press → Target Key Rule → Correct / Wrong Feedback
```

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出矩阵键盘按键是输入，LED 和串口文字是反馈证据。
2. 说明程序不是在“开锁”，而是在比较当前按键和教师指定目标键。
3. 在按键前预测某个键会得到 `CORRECT` 还是 `WRONG`。
4. 用表格表达 `Key Press → Target Key Rule → Feedback`。
5. 当反馈不符合预期时，沿按键读取、目标键规则和 LED 输出检查。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 确认 Arduino IDE、开发板驱动、上传程序和 Serial Monitor（串口监视器）可用。
- 教师课前安装并验证 `Keypad` 库，不让学生在课堂中处理库安装。
- 教师课前固定矩阵键盘行列引脚、键位映射和目标键。
- 教师课前上传一次示例程序，确认每个按键都能在 Serial Monitor 中显示正确字符。
- 教师课前确认外接 LED 的 GPIO、电阻、方向和 GND。
- 准备备用矩阵键盘、LED、电阻、跳线、USB 数据线和 1–2 块备用 ESP32。
- 本节只使用 USB 给 ESP32 供电，不使用独立电池、电源模块或高电压供电。
- 本节默认不使用蜂鸣器。若教师临时演示蜂鸣器，必须是课前确认 3.3V 兼容、低电流、短响；不作为学生默认实验。

教师课前填写并展示单键规则卡：

| 项目 | 教师课前锁定值 |
| --- | --- |
| 本节目标键 |  |
| 正确反馈 | LED 长亮约 0.8 秒，Serial Monitor 显示 `CORRECT` |
| 错误反馈 | LED 快闪 2 次，Serial Monitor 显示 `WRONG` |
| 学生可修改项 | 只修改 `targetKey` 的字符 |
| 学生不修改项 | 行列引脚、键位表、LED 引脚、供电方式 |
| 本节不做 | 多位密码 / 舵机 / 真门锁 / 安全认证 |

如果学生还没有稳定理解 J3 的“输入经过规则产生输出”，教师应只让学生观察和填写决策表，不要求学生独立修改代码。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 教师预配置 4×4 矩阵键盘 |
| 行引脚 | GPIO 13、14、27、26 |
| 列引脚 | GPIO 25、33、32、18 |
| 输出设备 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 观察证据 | Arduino IDE Serial Monitor，固定 `9600` |
| 默认目标键 | 教师课前指定，例如 `5` |
| 默认反馈 | 正确时 LED 长亮；错误时 LED 快闪 2 次 |

行列引脚和键位表由教师预先验证。学生本节不自行选择引脚，不重新排列键位表，也不把矩阵键盘原理扩写成主线。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 读取按键并执行目标键规则 |
| 4×4 矩阵键盘 | 每组 1 个，教师备用 1 个 | 提供单键输入 |
| 外接 5mm LED | 每组 1 个，每班备用 5–10 个 | 显示正确 / 错误反馈 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每班备用 5–10 个 | LED 限流 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 根 | 供电、上传、串口观察 |
| 跳线 | 每组按教师固定接线准备，每班备用 10–20 根 | 连接键盘、LED 和 GND |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见按不同键会得到正确 / 错误反馈 |
| 固定配置说明 | 10 分钟 | 明确目标键、LED 反馈和学生不改引脚 |
| 按键读取观察 | 15 分钟 | 确认每次只读一个按键字符 |
| 预测与目标键规则 | 25 分钟 | 预测按键是否匹配目标键并记录反馈 |
| 建模与调试 | 20 分钟 | 完成决策表并沿输入、规则、输出检查 |
| 总结与小挑战 | 10 分钟 | 用自己的话说明一个键怎样变成决定 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`一个按键怎样经过规则判断变成正确 / 错误决定？`

这个项目叫“密码门”，但今天不做真正的门，也不做真正的密码。我们只观察最小的一步：系统读到一个按键，然后判断它是不是教师指定的目标键。

```text
手指按键 → ESP32 读到字符 → 和目标键比较 → LED 与串口给出反馈
```

### Micro Knowledge（微知识：决定来自比较规则）

它在本节课中的作用：帮助你理解“正确 / 错误”不是键盘自己说的，而是程序比较后给出的结果。

矩阵键盘把一次按键变成一个字符，例如 `1`、`5` 或 `A`。程序把这个字符和目标键比较：相同就是 `CORRECT`，不同就是 `WRONG`。这就是一个很小的决策规则。今天不展开矩阵扫描原理、多位密码、加密、安全认证或门锁机构。

本节不展开：矩阵键盘内部扫描、按键去抖动库实现、真实门禁安全、舵机控制。

### Task 1（任务一：确认固定输入和反馈）

今天的系统模型是：

```text
Key Press → Compare with Target Key → Correct / Wrong Feedback
```

开始前完成检查表：

| 检查项 | 是 / 否 |
| --- | --- |
| 教师已经确认键盘库、行列引脚和键位映射可用 |
| 教师已经展示本节目标键 |
| 接线前 USB 已断开；教师确认后再连接 USB |
| 外接 LED 连接 GPIO 23、电阻和 GND |
| 我观察的是外接 LED，不是 ESP32 板载 LED |
| Serial Monitor 速率是 `9600` |
| 本节只测试单个按键，不输入多位密码 |
| 本节不接舵机、不接真实门锁、不使用无线或网页 |

### Task 2（任务二：先观察按键字符）

先上传或打开教师提供的按键读取程序。如果教师没有单独发文件，本节直接使用下面这个观察程序。它只打印按键字符，不判断正确 / 错误。

```cpp
#include <Keypad.h>

const byte ROWS = 4;
const byte COLS = 4;

char keys[ROWS][COLS] = {
  {'1', '2', '3', 'A'},
  {'4', '5', '6', 'B'},
  {'7', '8', '9', 'C'},
  {'*', '0', '#', 'D'}
};

byte rowPins[ROWS] = {13, 14, 27, 26};
byte colPins[COLS] = {25, 33, 32, 18};

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);

void setup() {
  Serial.begin(9600);
}

void loop() {
  char key = keypad.getKey();

  if (key) {
    Serial.print("key=");
    Serial.println(key);
  }
}
```

重点是这一行：

```cpp
char key = keypad.getKey();
```

它表示：如果有人按下一个键，程序尝试读出这个键对应的字符。

按下教师指定的 3 个测试键，每次只按一个键，记录 Serial Monitor 显示的字符。

| 我按下的键 | 我预测会读到的字符 | Serial Monitor 显示 | 是否一致 |
| --- | --- | --- | --- |
| 目标键 |  |  |  |
| 一个错误数字键 |  |  |  |
| 一个错误字母键 |  |  |  |

如果按 `5` 却显示别的字符，不急着改代码。先请教师确认键位表和键盘方向是否与本班实物一致。

### Task 3（任务三：把一个按键变成正确 / 错误决定）

现在只做一个规则：

```text
如果 key 等于 targetKey，就是 CORRECT。
否则，就是 WRONG。
```

先写预测：

| 按键 | 是否等于目标键 | 我预测结果 | 实际结果 | LED 反馈 |
| --- | --- | --- | --- | --- |
| 目标键 | 是 | `CORRECT` |  |  |
| 一个错误数字键 | 否 | `WRONG` |  |  |
| 一个错误字母键 | 否 | `WRONG` |  |  |

注意：今天不是让系统记住一串密码。每次只看当前这一个按键。

### Task 4（任务四：上传单键决策程序）

下面程序默认目标键是 `5`。教师可以在课前把它改成其他键。学生本节只允许修改 `targetKey`，不改引脚表。

```cpp
#include <Keypad.h>

const int ledPin = 23;
const char targetKey = '5';  // 教师课前指定，学生只改这一项

const byte ROWS = 4;
const byte COLS = 4;

char keys[ROWS][COLS] = {
  {'1', '2', '3', 'A'},
  {'4', '5', '6', 'B'},
  {'7', '8', '9', 'C'},
  {'*', '0', '#', 'D'}
};

byte rowPins[ROWS] = {13, 14, 27, 26};
byte colPins[COLS] = {25, 33, 32, 18};

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);

void showCorrect() {
  digitalWrite(ledPin, HIGH);
  delay(800);
  digitalWrite(ledPin, LOW);
}

void showWrong() {
  for (int i = 0; i < 2; i++) {
    digitalWrite(ledPin, HIGH);
    delay(120);
    digitalWrite(ledPin, LOW);
    delay(120);
  }
}

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, LOW);
}

void loop() {
  char key = keypad.getKey();

  if (key) {
    Serial.print("key=");
    Serial.print(key);
    Serial.print(" target=");
    Serial.print(targetKey);

    if (key == targetKey) {
      Serial.println(" result=CORRECT");
      showCorrect();
    } else {
      Serial.println(" result=WRONG");
      showWrong();
    }
  }
}
```

上传后，按目标键和两个错误键。每次只按一个键，等 LED 反馈结束后再按下一个键。

### Model（建模）

请把今天的模型写成一张表：

| 系统部分 | 本节发生了什么 |
| --- | --- |
| 真实世界动作 | 手指按下键盘上的一个键 |
| 输入读数 | ESP32 通过教师预配置键位表读到一个字符 |
| 转换规则 | 程序比较 `key == targetKey` |
| 输出反馈 | 正确时 LED 长亮；错误时 LED 快闪 2 次；串口显示结果 |

再画出简化链路：

```text
Key Press → Target Key Rule → Feedback
```

本节重点不是“做一个门锁”，而是看见：同一个键盘输入，经过规则比较后，系统才给出正确或错误反馈。

### Debug（调试）

如果反馈没有按预期出现，不直接说“键盘坏了”。按下面顺序检查：

| 检查点 | 看什么 |
| --- | --- |
| 输入动作 | 是否每次只按一个键，没有同时压住多个键 |
| 按键读取 | Serial Monitor 是否显示了 `key=` 后面的字符 |
| 键位映射 | 按下的键和显示字符是否一致；不一致时请教师检查键位表和键盘方向 |
| 目标键规则 | `targetKey` 是否和单键规则卡一致，字符是否加了单引号 |
| 决策输出 | 串口结果是 `CORRECT` 还是 `WRONG` |
| LED 输出链路 | GPIO 23、电阻、LED 方向和 GND 是否正确 |
| 观察窗口 | Serial Monitor 是否打开，速率是否是 `9600` |

改接线前先断开 USB，并请教师确认。不要为了“更像门锁”临时接舵机、锁扣或外部电源。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 把 `targetKey` 从 `5` 改成另一个单键，让同伴先预测哪些键会 `CORRECT`。
2. 设计一张新的单键规则卡，只改变目标键，不改变引脚和反馈方式。
3. 把 LED 的正确反馈从长亮改成闪 1 次，但错误反馈仍保持快闪 2 次。

挑战只改变目标键或 LED 反馈时长，不新增多位密码、舵机、蜂鸣器、OLED、网页、无线通信或真实门锁结构。

### Summary（总结）

请用自己的话完成三句话：

- 本节的输入来自：____。
- 程序判断正确 / 错误，是因为它比较了：____。
- LED 反馈改变，是因为：____。

最后再看一遍本节模型：

```text
Key Press → Target Key Rule → Correct / Wrong Feedback
```

今天不是为了做安全系统。今天只看见一件事：一个按键可以经过规则比较，变成系统的一个决定。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出矩阵键盘是输入，LED 和 Serial Monitor 是反馈证据。
- 学生能引用教师单键规则卡中的目标键。
- 学生能在按键前预测 `CORRECT / WRONG`。
- 学生能完成至少三行按键决策表：目标键、错误数字键、错误字母键。
- 学生能解释正确 / 错误来自 `key == targetKey`，不是键盘自己决定。
- 学生遇到异常时能先检查按键字符、目标键规则和 LED 输出链路。

## What Not To Teach（不教学内容）

本节不讲：

- 多位密码或按键序列。
- 真实门禁、认证、加密或安全系统。
- 舵机、锁扣、外部供电或机械结构。
- 蜂鸣器作为默认学生实验。
- OLED、网页、无线通信、PC 端程序或 Raspberry Pi。
- 矩阵键盘扫描原理和完整库实现。
- 按键去抖动、输入缓存、状态机或复杂数据结构。
