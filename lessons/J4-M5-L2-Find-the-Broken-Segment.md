# J4-M5-L2 Find the Broken Segment（找到出错的分段）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 通信失败时，怎样判断问题在哪一段 |
| 唯一主要新变量 | 不同问题段有不同证据 |
| 主要产出 | 通信错误定位图、单故障证据表 |

本节仍以串口日志为默认路径。连接问题只用教师准备的日志样例表达；学生不做网络排障。

## Experiment Setup and Preconfiguration（实验配置与预配置）

- 复用 L1 的消息解释样例。
- 教师准备三张单故障卡：没有发送、消息格式错误、接收方期待格式不同。
- 每次只看一张卡，不同时制造多个错误。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`没有反应时，问题一定在接收方吗？`

```text
Sender -> Message Content -> Channel -> Receiver -> Interpretation -> Output
```

### Task 1（任务一：认识证据段）

| 证据段 | 看到什么算出现 | 帮助判断什么 |
| --- | --- | --- |
| `SENT` | 有实际发送内容；`SENT:NONE` 表示没有新发送 | 发送是否发生 |
| `CHANNEL` | `OK` 或 `NO_NEW_MESSAGE` | 消息是否到达 |
| `RECEIVED` | 接收端看到的文本 | 内容是否一致 |
| `EXPECTED` | 接收方期待格式 | 解释规则是什么 |
| `INTERPRET` | `KNOWN_CONTROL` / `NO_MATCH` | 接收方是否理解 |
| `OUTPUT` | 输出结果 | 行为是否发生 |

### Task 2（任务二：分析单故障卡）

| 卡片 | 教师预设问题 | 样例证据 | 学生定位 |
| --- | --- | --- | --- |
| A | 没有发送新消息 | `SENT:NONE`、`CHANNEL:NO_NEW_MESSAGE` | 发送端或通道前段 |
| B | 消息格式错误 | `SENT:LEDON`、`RECEIVED:LEDON`、`INTERPRET:NO_MATCH` | 消息内容 |
| C | 接收方期待格式不同 | `SENT:LED:ON`、`RECEIVED:LED:ON`、`EXPECTED:LIGHT:ON`、`INTERPRET:NO_MATCH` | 解释规则 / 约定不一致 |

### Task 3（任务三：完成定位表）

| 故障卡 | 首个异常证据段 | 关键日志 | 我不会同时修改什么 |
| --- | --- | --- | --- |
| A |  |  |  |
| B |  |  |  |
| C |  |  |  |

### Task 4（任务四：画错误定位图）

```text
无预期输出
  ↓
是否有实际发送内容？（`SENT:NONE` 表示没有，停在发送端）
  ↓
CHANNEL 是否有新消息？
  ↓
RECEIVED 是否等于发送内容？
  ↓
RECEIVED 是否符合 EXPECTED？
  ↓
INTERPRET 是否为 KNOWN_CONTROL？
```

如果某一步答案是否定的，先停在这一段，不继续猜后面的段。

## Debug Rules（调试规则）

1. 先找最早缺失或异常的证据段。
2. 每次只定位一个错误变量。
3. 连接 / 通道不可用时由教师恢复或使用纸面日志。
4. 不把所有问题都叫作“网络坏了”。

## Assessment Signals（评估信号）

- 学生能把错误定位到发送、消息内容、通道、接收或解释规则。
- 学生能区分错误消息和没有新消息。
- 学生能说明为什么一次只制造一个错误。

## What Not To Teach（不教学内容）

本节不讲抓包、HTTP、无线配网、复杂日志系统、重试、超时、校验和、云服务、Raspberry Pi 或生产诊断。
