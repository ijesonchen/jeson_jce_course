# J5-M4-L1 Show the Right State（显示正确状态）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 哪些状态值得显示给观察者看 |
| 唯一主要新变量 | 选择一个有用显示项来帮助人理解系统 |
| 主要产出 | 字段来源表、文本仪表盘记录、删减理由 |

本节默认只使用 Serial Monitor 文本仪表盘，不做网页 UI、不配网、不使用本地 AP、浏览器或 Raspberry Pi。

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分原始输入、处理状态、输出状态和显示字段。
2. 说明一个显示项来自系统哪一段。
3. 判断某个字段是直接帮助调试，还是帮助较少。
4. 在增删显示项前预测人的理解会怎样变化。
5. 用字段来源表表达 `Input Value -> Display Item -> Human Interpretation`。

### Fixed Configuration（固定配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 输入设备 | 教师已验证的按钮 / 开关 |
| 输入引脚 | GPIO 27，`INPUT_PULLUP` |
| 可选输出 | 外接 LED 或板载安全输出，GPIO 23 |
| 观察端 | Arduino IDE Serial Monitor，`9600` |
| 默认字段 | `input`、`state`、`output`、`count` |

课堂 PC 只用于上传和 Serial Monitor。仪表盘就是串口文字，不是网页页面。

### Fixed Wiring（固定接线）

- 按钮 / 开关输入一端接 GPIO 27，另一端接 GND；程序使用 `INPUT_PULLUP`，所以按下或闭合时读数为 `LOW`。
- 如果使用外接 LED，GPIO 23 通过 220Ω / 330Ω 电阻连接 LED 长脚，LED 短脚接 GND。
- 重新插拔或调整接线前先断开 USB；教师先用基准程序确认输入和 LED / 输出都可工作。
- 学生本节不重新选择引脚、不改变供电方式、不新增传感器或显示器。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`一个系统运行时，人应该看哪些状态？`

只看 LED 亮灭，可能不知道系统读到了什么。只看输入读数，也可能不知道规则判断和输出。文本仪表盘把几个关键字段排在一起，帮助人判断系统是否正常。

```text
Input Value -> System State -> Display Item -> Human Interpretation
```

### Task 1（任务一：观察最小仪表盘）

上传教师提供的基准程序：

```cpp
const int inputPin = 27;
const int outputPin = 23;
int count = 0;

void setup() {
  Serial.begin(9600);
  pinMode(inputPin, INPUT_PULLUP);
  pinMode(outputPin, OUTPUT);
}

void loop() {
  int raw = digitalRead(inputPin);
  bool active = (raw == LOW);
  digitalWrite(outputPin, active ? HIGH : LOW);
  count++;

  Serial.print("count=");
  Serial.print(count);
  Serial.print(" input=");
  Serial.print(active ? "ACTIVE" : "IDLE");
  Serial.print(" state=");
  Serial.print(active ? "NEEDS_ATTENTION" : "NORMAL");
  Serial.print(" output=");
  Serial.println(active ? "ON" : "OFF");

  delay(500);
}
```

记录一次输入改变前后的显示。

| 本地输入 | `input` 字段 | `state` 字段 | `output` 字段 | LED / 输出 | 哪个字段最有帮助 |
| --- | --- | --- | --- | --- | --- |
| 松开 |  |  |  |  |  |
| 按下 |  |  |  |  |  |

### Task 2（任务二：给字段找来源）

| 显示项 | 来源系统段 | 它帮助人判断什么 | 如果删掉会怎样 |
| --- | --- | --- | --- |
| `count` | 消息更新 | 显示是否还在刷新 | 可能看不出旧消息 |
| `input` | 输入读取 | 系统读到什么 | 不知道问题是否来自输入 |
| `state` | 规则判断 | 系统怎样解释输入 | 不知道处理结果 |
| `output` | 输出行为 | 最终动作是什么 | 不知道输出是否跟判断一致 |

### Challenge（挑战）

删掉一个字段前先预测：删掉后还能不能定位问题？只允许删一个字段，不改网页、不加新传感器。

## Assessment Signals（评估信号）

- 学生能说明每个字段来自哪一段系统。
- 学生能说出哪个字段更直接帮助定位问题，哪个字段帮助较少，并说明删掉的代价。
- 学生能解释为什么 `count` 可以帮助判断显示是不是新的。

## What Not To Teach（不教学内容）

本节不讲网页、前端框架、图表库、数据库、云平台、Linux 服务、Raspberry Pi、账号或生产监控。
