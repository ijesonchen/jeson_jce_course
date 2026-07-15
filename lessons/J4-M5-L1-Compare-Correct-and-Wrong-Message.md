# J4-M5-L1 Compare Correct and Wrong Message（对比正确和错误消息）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 为什么差一个符号的消息会被接收方误解 |
| 唯一主要新变量 | 消息格式错误导致解释失败 |
| 主要产出 | 正确 / 错误消息对照表、消息格式说明 |

本节默认只使用 ESP32 + Serial Monitor 的消息样例。学生观察正确消息和错误消息造成的不同解释，不配置无线、不处理网络、不学习校验和。

## Experiment Setup and Preconfiguration（实验配置与预配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 观察端 | Arduino IDE Serial Monitor，`9600` |
| 默认消息 | `LED:ON`、`LEDON`、`LED:OF` |
| 输出证据 | Serial Monitor 中的 `INTERPRET` 和 `OUTPUT` 字段 |

课堂 PC 只用于上传和 Serial Monitor。LED 可作为教师演示输出，但本节默认靠日志证据完成。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`消息发出去了，为什么接收方还是不照做？`

```text
Sent Message -> Expected Format -> Receiver Interpretation -> Output
```

### Task 1（任务一：先预测接收方反应）

上传前先填预测表，不看运行结果。

| 发送消息 | 我预测接收方会不会理解 | 我预测的输出 |
| --- | --- | --- |
| `LED:ON` |  |  |
| `LEDON` |  |  |
| `LED:OF` |  |  |

### Task 2（任务二：观察实际日志）

上传教师提供的基准程序：

```cpp
const char expectedOn[] = "LED:ON";
const char expectedOff[] = "LED:OFF";

void printResult(const char *message) {
  Serial.print("SENT:");
  Serial.println(message);
  Serial.print("EXPECTED:");
  Serial.println("LED:ON or LED:OFF");

  if (strcmp(message, expectedOn) == 0) {
    Serial.println("INTERPRET:KNOWN_CONTROL");
    Serial.println("OUTPUT:LED=ON");
  } else if (strcmp(message, expectedOff) == 0) {
    Serial.println("INTERPRET:KNOWN_CONTROL");
    Serial.println("OUTPUT:LED=OFF");
  } else {
    Serial.println("INTERPRET:NO_MATCH");
    Serial.println("OUTPUT:LED=UNCHANGED");
  }
  Serial.println("---");
}

void setup() {
  Serial.begin(9600);
  delay(1000);
  printResult("LED:ON");
  printResult("LEDON");
  printResult("LED:OF");
}

void loop() {
}
```

### Task 3（任务三：填写对照表）

| 发送消息 | 接收方期待 | 解释结果 | 输出结果 | 我看到的差别 |
| --- | --- | --- | --- | --- |
| `LED:ON` | `LED:ON` 或 `LED:OFF` |  |  |  |
| `LEDON` | `LED:ON` 或 `LED:OFF` |  |  |  |
| `LED:OF` | `LED:ON` 或 `LED:OFF` |  |  |  |

### Task 4（任务四：说清格式约定）

```text
接收方不是猜意思。它按约定寻找 ________。
如果发送消息少了冒号或拼错，接收方会 ________。
```

## Debug Hints（调试提示）

| 现象 | 先检查哪一段 |
| --- | --- |
| 没有 `SENT` | 程序是否上传、Serial Monitor 是否打开 |
| 有 `SENT` 但没有 `INTERPRET` | 教师样例程序需要确认 |
| `INTERPRET:NO_MATCH` | 消息内容或格式和期待不一致 |

## Assessment Signals（评估信号）

- 学生能区分“消息发出”和“消息被理解”。
- 学生能指出冒号、拼写或完整格式对解释结果有影响。
- 学生能解释为什么错误消息不等于设备坏了。

## What Not To Teach（不教学内容）

本节不讲无线连接、校验和、重传、超时、加密认证、复杂日志、云服务、Raspberry Pi 或生产可靠性。
