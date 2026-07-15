# J3-M5-L1 See the Noise（看见噪声）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 为什么输入差不多没变，系统输出却会跳来跳去 |
| 唯一主要新变量 | 原始输入靠近阈值时会波动 |
| 主要产出 | 原始值记录表、直接判断观察表、输入波动说明 |

本节只观察噪声现象，不加入稳定规则。学生看到的是：光线读数靠近阈值时，单次判断可能让 LED 或状态频繁切换。

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Fixed Configuration（固定配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 输入 | 教师验证过的光敏电阻分压电路或光线模块 |
| 输入引脚 | GPIO 34 或教师统一指定的 ADC 引脚 |
| 可选输出 | LED 接 GPIO 23 |
| 观察端 | Arduino IDE Serial Monitor，`9600` |
| 阈值 | 教师课前选定并写入程序，例如 `2000` |

### Fixed Wiring（固定接线）

- 光线模块：VCC 接 3.3V，GND 接 GND，OUT 接教师指定 ADC 引脚。
- 如果使用分压光敏电阻，分压电路由教师预搭建或半成品提供，学生不现场设计电阻网络。
- LED 使用 220Ω / 330Ω 电阻限流：GPIO 23 -> 电阻 -> LED 长脚，LED 短脚 -> GND。
- 重新插拔或调整接线前先断开 USB；教师先用基准程序确认读数范围和 LED 输出。

学生本节不重新选引脚、不校准复杂阈值、不解释光敏电阻内部物理。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`为什么同一个阈值附近，系统有时亮、有时灭？`

```text
Raw Light Value -> Direct Threshold Decision -> LED / Serial Output
```

### Task 1（任务一：观察原始值）

上传教师提供的基准程序：

```cpp
const int lightPin = 34;
const int ledPin = 23;
const int threshold = 2000;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int raw = analogRead(lightPin);
  bool directOn = raw > threshold;
  digitalWrite(ledPin, directOn ? HIGH : LOW);

  Serial.print("raw=");
  Serial.print(raw);
  Serial.print(" threshold=");
  Serial.print(threshold);
  Serial.print(" direct=");
  Serial.println(directOn ? "ON" : "OFF");

  delay(300);
}
```

记录 8 行连续读数。

| 次数 | `raw` | `direct` | LED 是否改变 |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |
| 8 |  |  |  |

### Task 2（任务二：找跳动证据）

把读数分成三类：明显低于阈值、明显高于阈值、靠近阈值。

| 观察到的情况 | 我看到的证据 | 输出是否稳定 |
| --- | --- | --- |
| 明显低于阈值 |  |  |
| 明显高于阈值 |  |  |
| 靠近阈值 |  |  |

### Task 3（任务三：说清楚问题段）

```text
原始输入跳动，不等于 LED 坏了。
直接判断每次只看一个 `raw`，所以 ________。
```

## Debug Hints（调试提示）

| 现象 | 先检查哪一段 |
| --- | --- |
| `raw` 不变化 | 光线输入或教师预搭建电路 |
| `raw` 变化但 LED 不变 | 输出接线或 LED 输出行 |
| `raw` 在阈值附近跳动 | 本节核心现象，不急着修 |

## Assessment Signals（评估信号）

- 学生能指出原始值本身会轻微跳动。
- 学生能解释直接阈值判断为什么可能让输出频繁切换。
- 学生不会把每次跳动都判断为硬件损坏。

## What Not To Teach（不教学内容）

本节不讲平均值、滤波算法、统计学、控制理论、无线通信、Raspberry Pi、云服务或复杂数据记录。
