# J1-M4-L2 Change the Message Pattern（改变消息模式）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 不同状态文字怎样帮助人理解系统正在做什么 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 输出内容变化会改变人的理解 |
| 主要产出 | 状态到消息表、消息模式预测记录、显示记录表 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 说明本节仍使用 Serial Monitor（串口监视器，也就是本课的文字窗口）作为显示输出窗口。
2. 区分“能显示文字”和“用不同文字表达不同状态”。
3. 预测 `READY`、`RUNNING`、`DONE` 这类消息会让人怎样理解系统。
4. 用表格表达 `System State → Serial Text → Human Understanding`。
5. 说明为什么文字太短、太多或刷新太快都可能让人难以理解。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J1-M4-L1` 的 ESP32 + Serial Monitor 固定配置。
- 确认课堂统一使用 `9600`，程序和 Serial Monitor 设置都不改变。
- 准备一套可工作的基准程序，按顺序打印 `READY`、`RUNNING`、`DONE`。
- 准备 2–3 组可对比的文字模式，例如 `OK / GO / END` 与 `READY / RUNNING / DONE`。
- 确认 USB 数据线可上传程序，IDE 里选中的 ESP32 连接端口和 Serial Monitor 可正常打开。
- 本节不新增外接屏幕、传感器、按钮、LED、蜂鸣器、舵机、网页或通信设备。

### Experiment Setup（实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电与连接 | USB 数据线连接电脑和 ESP32 |
| 显示窗口 | Arduino IDE Serial Monitor |
| 固定速率 | `9600` |
| 基准消息 | `READY`、`RUNNING`、`DONE` |
| 状态来源 | 固定代码顺序，不使用输入设备 |
| 外接硬件 | 无 |
| 学生搭建 | 沿用 L1 USB 和 Serial Monitor 配置 |

本节硬件和窗口保持不变。`9600` 仍是程序和文字窗口要一致的速度编号。新的学习重点是：同一个显示窗口里，文字内容和排列方式会影响人对系统状态的理解。

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + Serial Monitor 示例 | 1 套 | 课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 运行消息模式程序 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 个 | 上传程序、供电和显示文字 |
| Serial Monitor | 每台电脑 1 个 | 观察消息模式 |

### Safety and Classroom Management（安全与课堂管理）

- `9600` 是本 Mission 的固定设置，学生不修改。
- 学生只改原来 `void loop()` 中三条 `Serial.println("...");` 的引号内容，或按教师允许修改显示顺序。
- `setup()` 和 `Serial.begin(9600);` 保持不变；不要新增第二个 `void loop()`。
- 不把本节变成字符串语法课。只要求学生知道：只改两个引号中间内容，保留双引号、右括号和分号。
- 不加入按钮或传感器来“触发状态”；本节的状态顺序来自固定程序。
- 如果窗口文字滚动太快，优先恢复教师给出的等待时间，不讲缓冲区或底层通信。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复现 L1 显示输出 | 10 分钟 | 确认 Serial Monitor 能显示文字 |
| 观察基准消息模式 | 15 分钟 | 看见 `READY → RUNNING → DONE` |
| 预测与改写文字 | 25 分钟 | 修改一组消息并记录人的理解变化 |
| 建立状态到消息表 | 20 分钟 | 把系统状态、显示文字和人的理解对应起来 |
| 调试与取舍 | 10 分钟 | 处理文字不清楚、太快或顺序混乱 |
| 总结 | 10 分钟 | 说出“消息模式帮助人理解状态” |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`不同状态文字怎样帮助人理解系统正在做什么？`

这节课不换硬件，不加入按钮、传感器或外接屏幕。我们只改变 Serial Monitor（串口监视器，也就是本课的文字窗口）里显示的文字，看不同消息会怎样影响人的理解。

### Display Path（显示路径：沿用 L1）

本节沿用同一条显示输出路径：

```text
Program Rule → Serial Print → Serial Monitor 9600 → Screen Text → Human Understanding
```

今天主要观察中间的文字内容：

```text
System State → Serial Text → Human Understanding
```

### Micro Knowledge（微知识：消息模式）

它在本节课中的作用：帮助你把一串显示文字和系统状态对应起来。

一条消息可以告诉人“系统现在是什么状态”。例如 `READY` 像是在说“可以开始了”，`RUNNING` 像是在说“正在运行”，`DONE` 像是在说“完成了”。如果只显示 `A`、`B`、`C`，程序也许知道含义，但人不一定容易理解。好的消息不一定很长，但应该让人能看出当前状态。本节继续使用 L1 的 Arduino IDE Serial Monitor 和 `9600` 设置。

本节不展开：完整 UI 设计、日志系统、错误码规范、通信消息格式。

### Task 1（任务一：观察基准消息模式）

先使用基准程序：

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println("READY");
  delay(1000);
  Serial.println("RUNNING");
  delay(1000);
  Serial.println("DONE");
  delay(2000);
}
```

上传后，沿用 L1 的窗口操作卡：看到“上传完成 / Done uploading”，打开 Arduino IDE Serial Monitor，并确认窗口速率是 `9600`。观察文字出现的顺序。

| 我看到的显示顺序 | 我认为它表示什么 |
| --- | --- |
| `READY → RUNNING → DONE` |  |

### Task 2（任务二：预测人的理解）

先不要改程序。读下面几组消息，预测别人看到后会怎样理解。

| 消息模式 | 我预测别人会理解为 | 哪一组更清楚 |
| --- | --- | --- |
| `READY → RUNNING → DONE` |  |  |
| `OK → GO → END` |  |  |
| `A → B → C` |  |  |

讨论时不要只说“我喜欢哪个”，要说清楚：哪条文字让人更容易知道系统状态。

### Task 3（任务三：改写一组消息）

每次只改变原来 `void loop()` 中三条 `Serial.println("...");` 的引号内容，不改 `setup()`，不改 `Serial.begin(9600);`，不改 IDE 里选中的 ESP32 连接端口，不新增第二个 `void loop()`，不新增硬件。

修改规则：

- 只改两个引号中间的内容。
- 保留双引号、右括号和分号。
- 如果 IDE 出现红色报错，先检查刚改过的那一行是不是少了引号、右括号或分号。

可选改写：

```cpp
Serial.println("WAITING");
delay(1000);
Serial.println("WORKING");
delay(1000);
Serial.println("FINISHED");
delay(2000);
```

记录你的实验：

| 我设计的状态 | 我打印的文字 | 别人看到后可能怎么理解 |
| --- | --- | --- |
| 准备好 |  |  |
| 正在运行 |  |  |
| 完成 |  |  |

### Task 4（任务四：观察不清楚的反例）

教师允许时，观察第一个反例：

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println("THE SYSTEM IS READY AND WAITING FOR THE NEXT STEP");
  delay(1000);
}
```

不要长时间运行这个反例。观察后回答：

| 现象 | 我觉得它是否容易读懂 | 原因 |
| --- | --- | --- |
| 很长的文字每秒出现一次 |  |  |

回到基准程序后，再观察第二个反例：

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println("READY");
  delay(100);
}
```

| 现象 | 我觉得它是否容易读懂 | 原因 |
| --- | --- | --- |
| 短文字刷新太快 |  |  |

两个反例都不要长时间运行。观察后回到基准程序。本节只用反例说明“显示给人看”也需要考虑清楚程度，不讨论底层速度或缓冲区。

### Model（建模）

请完成状态到消息表：

| System State | Serial Text | Human Understanding |
| --- | --- | --- |
| 准备好 | `READY` |  |
| 正在运行 | `RUNNING` |  |
| 完成 | `DONE` |  |
| 你自定义的状态 |  |  |

再补一句话：

```text
同一个 Serial Monitor，可以因为程序打印的________不同，让人理解到不同系统状态。
```

### Debug（调试）

如果消息模式不符合预期，先检查程序内容，再检查窗口设置。

| 检查点 | 看什么 |
| --- | --- |
| 是否重新上传 | 修改代码后有没有 Upload |
| 文字内容 | 引号里的文字是否正是你想显示的内容 |
| 标点符号 | 双引号、右括号和分号是否还在 |
| 显示顺序 | 三条 `Serial.println(...)` 的顺序是否正确 |
| 等待时间 | `delay()` 是否太短，导致看不清 |
| 固定速率 | 程序和窗口是否仍是 `9600` |
| Serial Monitor | 是否打开了 IDE 里选中的 ESP32 连接端口对应的窗口 |

如果你不确定哪一行影响了显示，每次只改一条 `Serial.println(...)`，再观察。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 设计一组三状态消息，让第一次看到的人也能理解：准备、运行、完成。
2. 比较 `OK` 和 `READY`：哪个更适合表示“系统准备好了”？为什么？
3. 把你的消息模式改成一张表：`系统状态 → 显示文字 → 人的理解`。

挑战只改变显示文字和教师允许的显示顺序，不新增 LCD、OLED、网页、传感器、按钮、无线通信或其他硬件。

### Summary（总结）

请完成三句话：

- 本节没有改变的显示窗口是：____。
- 本节改变的是：____。
- 好的状态文字应该：____。

最后再看一遍本节模型：

```text
System State → Serial Text → Human Understanding
```

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能说出 Serial Monitor 仍是同一个显示输出窗口。
- 学生能在修改消息前预测人的理解变化。
- 学生能完成状态到消息表。
- 学生能说明为什么 `READY`、`RUNNING`、`DONE` 比 `A`、`B`、`C` 更容易理解。
- 学生能指出消息不符合预期时应先检查文字内容、显示顺序、上传和 `9600` 设置。

## What Not To Teach（不教学内容）

本节不讲：

- 串口通信协议或波特率原理。
- Serial 库完整 API。
- 字符串类型、内存管理或日志系统。
- 完整 UI / UX 设计。
- LCD / OLED、网页或图形界面。
- 按钮、传感器、条件触发或输入系统。
- 第二块 ESP32、Raspberry Pi、无线通信或网络协议。
