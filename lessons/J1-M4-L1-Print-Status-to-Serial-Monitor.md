# J1-M4-L1 Print Status to Serial Monitor（把状态打印到串口监视器）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 程序怎样把一条状态信息显示给人看 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | Serial Monitor（串口监视器，也就是本课的文字窗口）可以作为显示输出窗口 |
| 主要产出 | 信息呈现路径、显示预测记录、最小实验记录 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出 Serial Monitor（串口监视器，也就是本课的文字窗口）是本系统的显示输出窗口。
2. 解释 `Serial.println("READY");` 会在窗口中显示一行 `READY`。
3. 在修改显示文字前预测窗口中会出现什么。
4. 画出 `Program Rule → Serial Print → Screen Text → Human Understanding`。
5. 当没有看到文字时，先检查程序、上传、USB、IDE 里选中的 ESP32 连接端口和窗口设置，而不是立刻更换硬件。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 确认 Arduino IDE、开发板驱动、IDE 里选中的 ESP32 连接端口和 Serial Monitor 可用。
- 准备一套可稳定打印 `READY` 的 ESP32 示例工程。
- 确认课堂统一使用 `9600`，程序中的 `Serial.begin(9600);` 与 Serial Monitor 右下角或设置栏中的速率一致。
- 确认每组 USB 线是数据线，不只是充电线。
- 准备 1–2 块备用 ESP32 DevKit 或课堂统一 ESP32 开发板、若干备用 USB 数据线。
- 本节不需要外接 LED、LCD、OLED、传感器、第二块 ESP32、Raspberry Pi、网页或无线通信。
- 如果学生第一次使用 ESP32 IDE，教师应提前完成环境配置，避免把 IDE 安装和本节输出模型混在一起。

### Experiment Setup（实验配置）

本节使用固定配置，避免把学习负担放在窗口和 IDE 里选中的 ESP32 连接端口上。

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电与连接 | USB 数据线连接电脑和 ESP32 |
| 显示窗口 | Arduino IDE Serial Monitor |
| 固定速率 | `9600` |
| 输出内容 | 先打印 `READY` |
| 外接硬件 | 无 |
| 学生搭建 | 学生只连接 USB；IDE 里选中的 ESP32 连接端口和窗口由教师先演示，学生再操作 |

本节把 Serial Monitor（串口监视器，也就是本课的文字窗口）当作“显示输出窗口”，不是把串口作为通信协议来讲。`9600` 是程序和文字窗口要一致的速度编号。核心关系是：程序中的状态文字怎样变成屏幕上可读的一行文字。

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + Serial Monitor 示例 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1–2 块 | 运行显示输出程序 |
| USB 数据线 | 每组 1 根，每 5 组备用 1–2 个 | 上传程序、供电和显示文字 |
| Arduino IDE Serial Monitor | 每台电脑 1 个 | 观察文字输出 |

### Safety and Classroom Management（安全与课堂管理）

- 只使用 USB 给 ESP32 供电，不使用独立电源、电池盒或电源模块。
- 学生不插拔开发板上的芯片或跳线，不新增外接电路。
- 如果看不到 IDE 里选中的 ESP32 连接端口或上传失败，先由教师确认电脑、USB 线和开发板。
- Serial Monitor 统一设置为 `9600`；本节不让学生尝试其他速率。
- 不把“没显示文字”直接归因于 ESP32 坏了，要先按显示输出链路检查。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见 Serial Monitor 上出现一行 `READY` |
| 固定配置 | 15 分钟 | 确认 USB、IDE 里选中的 ESP32 连接端口、上传和 `9600` 窗口 |
| 最小程序 | 15 分钟 | 理解程序规则怎样打印文字 |
| 预测与实验 | 20 分钟 | 改一条文字并预测显示结果 |
| 建模与调试 | 20 分钟 | 画信息呈现路径，处理没有文字的情况 |
| 总结 | 10 分钟 | 用自己的话说明显示作为输出 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`程序怎样把一条状态信息显示给人看？`

前面的 Mission 里，程序可以让灯亮、蜂鸣器响、舵机动。今天不新增外接屏幕、传感器或网页，只看一种新的输出：程序把一条文字显示在 Serial Monitor 里。

### Fixed Display Path（固定显示路径）

本节的显示输出路径是：

```mermaid
flowchart LR
  RULE[Program Rule] --> PRINT[Serial Print]
  PRINT --> MONITOR[Serial Monitor 9600]
  MONITOR --> TEXT[Screen Text]
  TEXT --> HUMAN[Human Understanding]
```

中文读法是：程序规则 → Serial 打印 → Serial Monitor 9600 → 屏幕文字 → 人理解系统状态。

### Micro Knowledge（微知识：Serial Monitor）

它在本节课中的作用：把 ESP32 程序打印出的文字显示给人看。

Serial Monitor（串口监视器，也就是本课的文字窗口）可以看作 Arduino IDE 里的一个小显示窗口。程序运行时，如果执行了 `Serial.println("READY");`，窗口里就会出现一行 `READY`。今天我们只用它观察程序输出的文字，不研究串口通信底层，也不把它当成两个设备互相通信的课程。`9600` 是程序和文字窗口要一致的速度编号，本节固定使用 `9600`，不要改成其他数字。

本节不展开：波特率原理、缓冲区、完整 Serial API、串口通信协议。

### Task 1（任务一：打开最小显示程序）

先使用这段程序：

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println("READY");
  delay(1000);
}
```

上传后，按这张“窗口操作卡”操作：

1. 点击 Upload 上传程序。
2. 看到 IDE 提示“上传完成 / Done uploading”。
3. 打开 Arduino IDE Serial Monitor。
4. 确认窗口速率选择 `9600`。

你应该每隔大约 1 秒看到一行：

```text
READY
```

如果没有反复出现，或窗口没有显示新文字，请先不要乱改代码，后面会按显示路径检查。

### Task 2（任务二：预测窗口文字）

先填预测，再上传观察。

| 程序中的文字 | 我预测窗口会显示 | 实际显示 | 是否符合预测 |
| --- | --- | --- | --- |
| `"READY"` |  |  |  |
| `"HELLO"` |  |  |  |
| `"SYSTEM READY"` |  |  |  |

每次只改 `Serial.println("...");` 两个引号中间的文字。保留双引号、右括号和分号，不要改 `Serial.begin(9600);`，不要改 IDE 里选中的 ESP32 连接端口，不要新增外接硬件。若 IDE 出现红色报错，先检查刚改过的那一行是不是少了引号、右括号或分号。

### Task 3（任务三：观察显示节奏）

这一步只观察，不作为本节主要变量。程序中的：

```cpp
delay(1000);
```

表示每次打印后等一会儿，所以窗口不会刷得太快。如果文字太快出现，人反而不容易看清。

| 等待时间 | 我看到的显示节奏 |
| --- | --- |
| `delay(1000)` |  |

本节不要求你比较很多等待时间，只要知道文字出现太快会影响观察。

### Model（建模）

请完成今天的信息呈现路径：

```text
Program Rule → Serial Print → Screen Text → Human Understanding
```

再补全表格：

| 系统部分 | 今天对应什么 |
| --- | --- |
| Program Rule |  |
| Serial Print |  |
| Screen Text |  |
| Human Understanding |  |

想一想：`READY` 比 `R` 更容易让人理解什么？为什么？

### Debug（调试）

如果没有看到文字，按下面顺序检查：

```text
程序规则 → 上传结果 → USB 数据线 → IDE 里选中的 ESP32 连接端口 → Serial Monitor → 9600 设置
```

| 检查点 | 看什么 |
| --- | --- |
| 程序规则 | 是否有 `Serial.begin(9600);` 和 `Serial.println("READY");` |
| 上传结果 | IDE 是否提示“上传完成 / Done uploading” |
| USB 数据线 | ESP32 是否接到电脑，数据线是否可上传 |
| IDE 里选中的 ESP32 连接端口 | IDE 是否选择了正确的 ESP32 连接端口 |
| Serial Monitor | 窗口是否已经打开 |
| 9600 设置 | 窗口速率是否是 `9600` |

每次只改一处，再观察文字是否出现。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 把 `READY` 改成一句更清楚的状态文字，例如 `SYSTEM READY`。
2. 比较 `OK` 和 `READY`，说说哪个更适合表示“系统准备好了”。
3. 画一张自己的“程序文字 → 屏幕文字 → 人的理解”图。

挑战只改变文字，不新增 LCD、OLED、网页、传感器、按钮、无线通信或其他硬件。

### Summary（总结）

请用自己的话完成三句话：

- 这节课的显示输出窗口是：____。
- 程序让文字出现，是因为：____。
- 如果看不到文字，我会先检查：____。

最后再看一遍本节模型：

```text
Program Rule → Serial Print → Screen Text → Human Understanding
```

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出 Serial Monitor 是显示输出窗口。
- 学生能解释 `Serial.println("READY");` 会显示什么。
- 学生能在修改文字前预测窗口显示结果。
- 学生能画出信息呈现路径。
- 学生看不到文字时能提出至少两个分段检查点，并记得检查 `9600`。

## What Not To Teach（不教学内容）

本节不讲：

- 串口通信底层原理。
- 波特率计算、缓冲区或数据帧。
- Serial 库完整 API。
- LCD / OLED 外接屏幕。
- 网页显示、UI 设计或字体排版。
- 传感器、按钮输入、条件判断。
- 第二块 ESP32、Raspberry Pi、无线通信或网络协议。
