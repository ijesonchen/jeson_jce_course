# J3-M5-L2 Add One Stability Rule（添加一条稳定规则）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 怎样让系统不被一次跳动骗到 |
| 唯一主要新变量 | 加入固定的连续 3 次确认规则 |
| 主要产出 | 直接判断 / 稳定判断对比表、稳定规则链路图 |

本节只加入一种稳定策略：连续 3 次相同方向的判断后，才改变稳定决定。学生不比较多种算法，不改变确认次数。

## Experiment Setup and Preconfiguration（实验配置与预配置）

- 复用 L1 的 ESP32、光线输入、可选 LED 和 Serial Monitor。
- 教师提供已经验证过的阈值和读数环境。
- 学生只观察 `direct`、`count`、`stable` 字段，不改传感器接线、不调确认次数。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`如果只看一次读数不可靠，系统可以怎样更谨慎？`

```text
Raw Value -> Direct Decision -> 3-Time Confirmation -> Stable Decision
```

### Task 1（任务一：预测稳定规则）

本节初始 `stable=OFF`。LED 跟随 `stable`，不是每次都跟随 `direct`。

| 连续读数判断 | 直接判断会怎样 | 连续 3 次确认后会怎样 |
| --- | --- | --- |
| ON, OFF, ON | 可能来回变 |  |
| ON, ON, ON | ON |  |
| OFF, OFF, ON | 可能最后变 ON |  |

### Task 2（任务二：运行对比程序）

```cpp
const int lightPin = 34;
const int ledPin = 23;
const int threshold = 2000;

int onCount = 0;
int offCount = 0;
bool stableOn = false;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int raw = analogRead(lightPin);
  bool directOn = raw > threshold;

  if (directOn) {
    onCount++;
    offCount = 0;
  } else {
    offCount++;
    onCount = 0;
  }

  if (onCount >= 3) {
    stableOn = true;
  }
  if (offCount >= 3) {
    stableOn = false;
  }

  digitalWrite(ledPin, stableOn ? HIGH : LOW);

  Serial.print("raw=");
  Serial.print(raw);
  Serial.print(" direct=");
  Serial.print(directOn ? "ON" : "OFF");
  Serial.print(" onCount=");
  Serial.print(onCount);
  Serial.print(" offCount=");
  Serial.print(offCount);
  Serial.print(" stable=");
  Serial.println(stableOn ? "ON" : "OFF");

  delay(300);
}
```

记录 8 行观察结果。

先看两行已填示例：

| 示例 | `raw` | `direct` | `onCount` / `offCount` | `stable` | LED |
| --- | --- | --- | --- | --- | --- |
| A | 2020 | ON | 1 / 0 | OFF | OFF |
| B | 2030 | ON | 2 / 0 | OFF | OFF |

| 次数 | `raw` | `direct` | `onCount` / `offCount` | `stable` | LED |
| --- | --- | --- | --- | --- | --- |
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| 4 |  |  |  |  |  |
| 5 |  |  |  |  |  |
| 6 |  |  |  |  |  |
| 7 |  |  |  |  |  |
| 8 |  |  |  |  |  |

### Task 3（任务三：画稳定规则链路）

```text
raw -> direct -> on/off count -> stable decision -> LED
```

用一句话说明：

```text
连续 3 次确认让系统更稳定，因为 ________。
```

## Debug Hints（调试提示）

| 现象 | 先检查哪一段 |
| --- | --- |
| `direct` 在变，`stable` 不变 | 是否还没连续满足 3 次 |
| `stable` 变了但 LED 不变 | 输出段或教师确认接线 |
| 学生想改 3 次为 2 次或 5 次 | 暂停；本节固定确认次数，只观察规则效果 |

## Assessment Signals（评估信号）

- 学生能区分直接判断和稳定判断。
- 学生能用计数证据说明为什么 `stable` 暂时不变。
- 学生不会把本节扩展成平均值、滤波或参数调优课。

## What Not To Teach（不教学内容）

本节不讲简单平均、窗口平均、滤波算法、统计学、确认次数优化、控制理论、复杂日志或多传感器。
