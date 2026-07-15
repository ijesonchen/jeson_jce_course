# J3-M4-L2 Predict Several Steps（预测几个步骤）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 连续几次输入后，系统会到达哪个状态 |
| 唯一主要新变量 | 用状态图预测连续输入 |
| 主要产出 | 连续输入预测表、状态路径记录、状态图说明 |

本节沿用 L1 的按钮 + LED 两状态系统，不新增硬件，不新增第三状态。重点是先用状态图预测，再用实际按钮事件验证。

## Experiment Setup and Preconfiguration（实验配置与预配置）

- 复用 L1 的 ESP32、按钮、LED 和 Serial Monitor。
- 教师确认按钮事件仍然稳定，一次按下只作为一次事件。
- 学生不改按钮接法，不改事件读取函数，不加入计时器或长按规则。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`如果连续按几次按钮，能不能不试也预测最后状态？`

状态图可以像地图一样使用。你从当前状态出发，每遇到一次输入事件，就沿箭头走一步。

```text
[LED_OFF] --按一下--> [LED_ON]
[LED_ON]  --按一下--> [LED_OFF]
```

### Task 1（任务一：先预测状态路径）

教师指定起点，例如 `LED_OFF`。按按钮前先填表。

| 起始状态 | 第几次事件 | 我预测事件后状态 | 实际 Serial Monitor | 是否一致 |
| --- | --- | --- | --- | --- |
| `LED_OFF` | 1 |  |  |  |
| 上一行结果 | 2 |  |  |  |
| 上一行结果 | 3 |  |  |  |
| 上一行结果 | 4 |  |  |  |

不要边按边猜。先在纸上沿状态图走完，再操作按钮验证。

### Task 2（任务二：使用带编号的状态程序）

本节可以沿用 L1 程序，也可以使用下面这个带事件编号的版本。

```cpp
const int buttonPin = 27;
const int ledPin = 23;

bool ledOn = false;
bool lastPressed = false;
int eventCount = 0;

bool readOneButtonEvent() {
  bool pressed = (digitalRead(buttonPin) == LOW);
  bool eventHappened = pressed && !lastPressed;
  lastPressed = pressed;
  delay(30);
  return eventHappened;
}

void setup() {
  Serial.begin(9600);
  pinMode(buttonPin, INPUT_PULLUP);
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, LOW);
  Serial.println("START state=LED_OFF");
}

void loop() {
  if (readOneButtonEvent()) {
    eventCount++;
    Serial.print("event=");
    Serial.print(eventCount);
    Serial.print(" before=");
    Serial.print(ledOn ? "LED_ON" : "LED_OFF");

    ledOn = !ledOn;
    digitalWrite(ledPin, ledOn ? HIGH : LOW);

    Serial.print(" after=");
    Serial.println(ledOn ? "LED_ON" : "LED_OFF");
  }
}
```

### Task 3（任务三：解释奇偶规律）

观察 1 次、2 次、3 次、4 次按钮事件后，完成表格。

| 事件次数 | 从 `LED_OFF` 出发的状态 | 我能用状态图解释吗 |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |

如果学生发现“偶数次回到起点”，可以说这是状态图的规律。不要把本节变成数学证明课。

### Challenge（挑战）

1. 从 `LED_ON` 起步，预测连续三次事件后的状态。
2. 给同伴一串事件次数，让他先画路径再按按钮。
3. 解释为什么“按住不放”和“按了三次”不是同一个输入序列。

### Debug Hints（调试提示）

| 现象 | 先检查哪一段 |
| --- | --- |
| 预测第一步就错 | 起始状态是否写错 |
| 第二步以后错 | 是否每一行都以上一行结果作为当前状态 |
| Serial Monitor 跳过事件编号 | 按钮事件读取需要教师确认 |
| LED 和 `after=` 不一致 | 输出链路或程序版本 |

## Assessment Signals（评估信号）

- 学生能先写完整预测表再操作。
- 学生能用状态图沿箭头走多步。
- 学生能说明连续输入的结果取决于起点和事件次数。
- 学生不会把连续预测写成普通阈值表。

## What Not To Teach（不教学内容）

本节不讲多状态菜单、复杂计时、长按 / 双击识别、事件队列、中断或正式状态机术语。
