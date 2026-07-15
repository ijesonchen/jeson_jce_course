# J5-M4-L2 Separate Input, Decision, Output（分开输入、决定和输出）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 显示结构怎样帮助人分清输入、判断和输出 |
| 唯一主要新变量 | 把仪表盘字段分成输入 / 判断 / 输出三栏 |
| 主要产出 | 三栏仪表盘模型、字段重排记录、理解对比表 |

本节沿用 L1 的硬件和 Serial Monitor。学生只重排或重命名一个显示字段，不新增网页、网络或多个传感器。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`把输入、判断和输出混在一起显示，为什么容易误解？`

系统调试时，人需要知道问题在哪一段。三栏结构让我们分清：系统读到什么、系统怎么判断、系统做了什么。

```text
Input Column | Decision Column | Output Column
```

### Task 1（任务一：比较两种显示）

乱序显示：

```text
output=ON count=18 state=NEEDS_ATTENTION input=ACTIVE
```

三栏显示：

```text
INPUT input=ACTIVE | DECISION state=NEEDS_ATTENTION | OUTPUT led=ON | count=18
```

| 显示方式 | 5 秒内圈出输入字段了吗 | 5 秒内圈出判断字段了吗 | 5 秒内圈出输出字段了吗 |
| --- | --- | --- | --- |
| 乱序显示 | 是 / 否 | 是 / 否 | 是 / 否 |
| 三栏显示 | 是 / 否 | 是 / 否 | 是 / 否 |

### Task 2（任务二：上传三栏显示程序）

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
  bool active = (digitalRead(inputPin) == LOW);
  bool ledOn = active;
  digitalWrite(outputPin, ledOn ? HIGH : LOW);
  count++;

  Serial.print("INPUT input=");
  Serial.print(active ? "ACTIVE" : "IDLE");
  Serial.print(" | DECISION state=");
  Serial.print(active ? "NEEDS_ATTENTION" : "NORMAL");
  Serial.print(" | OUTPUT led=");
  Serial.print(ledOn ? "ON" : "OFF");
  Serial.print(" | count=");
  Serial.println(count);

  delay(500);
}
```

### Task 3（任务三：只改一个显示标签）

选择一个标签改得更清楚，例如把 `state=NEEDS_ATTENTION` 改成 `decision=ATTENTION`。不要同时改规则、输入接法和输出硬件。

| 我修改的标签 | 修改前可能误解 | 修改后更清楚在哪里 |
| --- | --- | --- |
|  |  |  |

### Model（建模）

完成三栏字段来源表。

| 栏位 | 字段 | 来源 | 帮助判断的问题 |
| --- | --- | --- | --- |
| Input |  |  |  |
| Decision |  |  |  |
| Output |  |  |  |

## Assessment Signals（评估信号）

- 学生能把字段放入输入、判断、输出三栏。
- 学生能说明显示结构会影响人的理解速度。
- 学生能只修改一个标签或字段顺序，不改变系统行为。

## What Not To Teach（不教学内容）

本节不讲复杂 UI 布局、CSS、网页前端、数据库、网络协议、Raspberry Pi 或生产级仪表盘。
