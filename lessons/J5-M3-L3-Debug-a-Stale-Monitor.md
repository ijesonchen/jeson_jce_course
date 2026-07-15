# J5-M3-L3 Debug a Stale Monitor（调试过期的观察端）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 观察端不更新时，怎样判断状态停在哪一段 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 用更新证据定位观察端过期问题 |
| 主要产出 | 过期观察端故障定位图、更新证据记录、一次诊断说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分“输入没有变化”和“观察端没有收到新消息”。
2. 使用 `count`、`raw`、`status` 和 Serial Monitor 更新时间迹象判断消息是否还在更新。
3. 沿 `本地输入 → ESP32 读数 → 状态消息 → Serial Monitor → 人的判断` 分段检查。
4. 在修复前先写出过期位置预测和证据。
5. 画出一张过期观察端故障定位图，说明自己把问题定位到哪一段。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M3-L2` 的一块 ESP32 + 一个已验证按钮 / 开关输入 + Serial Monitor 观察端。
- 教师准备 1 套正常基准程序：持续打印 `count=... raw=... status=...`。
- 教师准备 1 张默认学生故障卡：程序在第 5 条消息后停止更新。每次只启用这一个故障，不同时制造接线错误、端口错误和字段错误。
- 教师可另备纸面案例：Serial Monitor 速率错误、看错端口、输入线松动、状态标签误导。默认不让学生同时排查这些问题。
- 教师提前确认 GPIO 27、`INPUT_PULLUP`、USB 数据线、Board / Port 和 Serial Monitor `9600`。
- 准备备用按钮或开关、跳线、USB 数据线和 1-2 块备用 ESP32。
- 本节不新增 LED、蜂鸣器、第二块 ESP32、网页、Wi-Fi、云服务、数据库或 Raspberry Pi。

课堂 PC 仍只用于上传和 Serial Monitor 观察。学生要建模的是状态消息新旧和故障定位，不是 PC 系统、网络或监控平台。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 面包板按钮或教师固定的开关 |
| 输入引脚 | GPIO 27 |
| 输入接法 | GPIO 27 → 按钮 / 开关 → GND，程序使用 `INPUT_PULLUP` |
| 观察端 | Arduino IDE Serial Monitor |
| 串口速率 | `9600` |
| 正常更新证据 | `count` 持续增加，`raw` 和 `status` 随输入变化 |
| 默认故障卡 | `simulateStaleAfterFive = true`，第 5 条消息后不再打印新状态 |
| 学生修改边界 | 先定位，再只改一处故障开关；不改接线、不改字段名、不新增界面 |

固定检查链：

```text
本地输入动作 → ESP32 程序读数 → 状态消息更新 → Serial Monitor 显示 → 人的判断
```

### Suggested Fault Cards（建议故障卡）

默认学生实操只使用 A。B、C、D、E 由教师演示或作为纸面案例，不进入默认通过要求。

| 故障卡 | 现象 | 目标定位段 |
| --- | --- | --- |
| A：默认学生卡：第 5 条后停止更新 | `count=5` 后没有新行；按钮变化也不再出现新消息 | 状态消息更新 |
| B：教师演示：Serial Monitor 速率错误 | 文字乱码或不可读 | 观察端设置 |
| C：纸面案例：看错端口或旧窗口 | 当前板子在运行，但观察窗口没有新消息 | Serial Monitor / 人的判断 |
| D：纸面案例：输入线松动 | `count` 持续增加，但 `raw` 不随按钮变化 | 本地输入 / ESP32 读数 |
| E：纸面案例：状态标签误导 | `raw` 正常变化，但 `status` 标签让人误解 | 消息格式 / 人的解释 |

课堂主线只要求完整诊断 A。其他案例用于帮助学生迁移定位图，避免把本节变成广泛电脑或硬件排错。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 按钮 / 开关结构化消息系统 | 1 套 | 课前验证和课堂演示 |
| 默认故障卡或故障程序 | 每组 1 张起 | 过期观察端定位训练 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 读取输入并发送状态消息 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| Breadboard | 每组 1 块 | 固定输入连接 |
| 按钮 / 开关 | 每组 1 个，教师备用 2-4 个 | 产生本地输入状态 |
| 跳线 | 每组 3-5 根，每班备用 10-20 根 | 连接输入和 GND |
| 故障证据记录表 | 每名学生 1 张 | 写预测、证据和修复结果 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 恢复正常基准 | 10 分钟 | 确认 `count` 增加、输入变化、状态消息更新 |
| 建立“新旧消息”判断 | 15 分钟 | 区分输入不变和消息不更新 |
| 观察默认故障 | 15 分钟 | 描述 `count` 停住后的现象，不急着修 |
| 分段定位与修复 | 25 分钟 | 每组处理一个过期消息故障并记录证据 |
| 案例迁移与建模 | 15 分钟 | 用纸面案例完善过期观察端故障定位图 |
| 总结与小挑战 | 10 分钟 | 用自己的话说明如何判断观察端是否可信 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`观察端不更新时，怎样判断状态停在哪一段？`

Serial Monitor 上最后一行可能写着 `status=IDLE`。但这行文字是刚刚发出的，还是已经停住很久了？如果观察端过期，人就可能相信一个旧状态。今天我们不新增网络或界面，只用最小串口消息判断观察端是否新鲜。

### Known-good Baseline（正常基准）

正常系统应该有三种证据：

| 证据 | 正常表现 |
| --- | --- |
| 更新编号 | `count` 每秒增加 |
| 原始输入 | 按下 / 松开时，`raw` 在 `PRESSED` / `RELEASED` 之间变化 |
| 状态标签 | `status` 跟着本班固定规则变化 |

只有先知道正常证据，后面才知道缺了哪一段。

### Micro Knowledge（微知识：旧消息会误导人）

观察端最危险的问题之一，不是显示错字，而是停在旧状态。旧消息看起来也像正常消息，但它没有继续更新。`count` 就像每张小纸条的编号，如果编号不再增加，就说明观察端没有看到新的状态。调试时先判断消息是否还在变新，再判断输入和状态标签是否正确。

本节不展开：生产监控、心跳协议、超时算法、网络诊断工具、日志系统或浏览器刷新机制。

### Task 1（任务一：使用正常基准程序）

先上传正常版本。它会持续打印结构化状态消息。

```cpp
const int inputPin = 27;

unsigned long messageCount = 0;

const char* activeStatusText = "ACTIVE";
const char* idleStatusText = "IDLE";

const bool simulateStaleAfterFive = false;

void setup() {
  Serial.begin(9600);
  pinMode(inputPin, INPUT_PULLUP);
}

void loop() {
  if (simulateStaleAfterFive && messageCount >= 5) {
    delay(1000);
    return;
  }

  int inputState = digitalRead(inputPin);
  bool activeNow = (inputState == LOW);

  messageCount++;

  Serial.print("count=");
  Serial.print(messageCount);

  Serial.print(" raw=");
  if (activeNow) {
    Serial.print("PRESSED");
  } else {
    Serial.print("RELEASED");
  }

  Serial.print(" status=");
  if (activeNow) {
    Serial.println(activeStatusText);
  } else {
    Serial.println(idleStatusText);
  }

  delay(1000);
}
```

正常记录：

| 观察项 | 我看到什么 |
| --- | --- |
| `count` 是否持续增加 |  |
| 按下 / 松开时 `raw` 是否变化 |  |
| `status` 是否按本班规则变化 |  |
| Serial Monitor 速率是否为 `9600` |  |

### Task 2（任务二：先预测过期现象）

如果消息停在第 5 条，预测会发生什么：

| 问题 | 我的预测 |
| --- | --- |
| `count` 会不会继续增加 |  |
| 按钮变化后 Serial Monitor 会不会出现新行 |  |
| 最后一行还能不能代表当前输入 |  |
| 人应该相信最后一行，还是先检查更新证据 |  |

预测完再拿故障卡。

### Task 3（任务三：观察默认故障卡）

默认故障卡只改变一处：

```cpp
const bool simulateStaleAfterFive = true;
```

其他代码、接线、字段名和 Serial Monitor 设置都不改。上传后观察，先不要修。

| 观察项 | 记录 |
| --- | --- |
| 最后出现的 `count` 是多少 |  |
| 停住前最后的 `raw` 是什么 |  |
| 停住前最后的 `status` 是什么 |  |
| 按下 / 松开后有没有新消息 |  |
| 我第一眼怀疑哪一段 |  |

只写现象，不写“电脑坏了”或“按钮坏了”。

### Task 4（任务四：按路径分段检查）

按照下面顺序检查。每次只检查一个可疑段。

```text
本地输入动作 → ESP32 读数 → 状态消息更新 → Serial Monitor 显示 → 人的判断
```

| 检查段 | 正常证据 | 过期时的证据 | 我看到的证据 |
| --- | --- | --- | --- |
| 本地输入动作 | 按钮 / 开关确实改变位置 | 输入动作发生，但观察端不一定有新证据 |  |
| ESP32 读数 | `raw` 随输入变化 | 如果没有新消息，就无法从观察端确认新读数 |  |
| 状态消息更新 | `count` 持续增加 | `count` 停在旧编号 |  |
| Serial Monitor 显示 | 每秒出现新行 | 窗口停在旧行或没有新行 |  |
| 人的判断 | 根据新消息判断当前状态 | 不能把旧消息当成当前状态 |  |

如果 `count` 停住，先把问题定位到“状态消息没有继续更新”。不要先拔接线，也不要把状态标签改来改去。

### Task 5（任务五：修复一处并恢复基准）

定位后，只修一处：

```cpp
const bool simulateStaleAfterFive = false;
```

重新上传后，必须重新看到正常基准：

```text
count=6 raw=...
count=7 raw=...
count=8 raw=...
```

并且按下 / 松开时 `raw` 和 `status` 能随输入变化。

完成修复记录：

| 项目 | 记录 |
| --- | --- |
| 我定位的问题段 |  |
| 关键证据 |  |
| 我只修改了哪一处 |  |
| 修复后 `count` 是否继续增加 |  |
| 修复后输入变化是否出现新消息 |  |

### Task 6（任务六：迁移到其他过期案例）

下面案例不一定都要实际操作。请判断先看哪一段。

| 现象 | 先看哪段 | 可能解释 |
| --- | --- | --- |
| Serial Monitor 文字乱码 | 观察端设置 | 速率可能不是 `9600` |
| 观察端没有新行，但老师确认板子在运行 | Serial Monitor / 人的判断 | 可能看错端口或旧窗口 |
| `count` 一直增加，但 `raw` 不随按钮变化 | 本地输入 / ESP32 读数 | 输入线或 GPIO 读数可能有问题 |
| `raw` 正常变化，但 `status` 让人误解 | 消息格式 / 人的解释 | 状态标签不清楚或字段含义不一致 |
| 最后一行很正常，但 `count` 停住 | 状态消息更新 | 观察端看到的是旧状态 |

这些案例帮助你看到：过期问题不一定都在同一段。先找证据，再决定检查哪里。

### Model（建模：过期观察端故障定位图）

请把今天的定位方法画成图。可以使用下面模板：

```text
观察端状态不可信
  ↓
先看 count 是否继续增加
  ↓
如果 count 停住，定位到状态消息更新 / 观察端更新问题
  ↓
如果 count 增加，再看 raw 是否随输入变化
  ↓
如果 raw 正常，再看 status 标签是否清楚
  ↓
最后判断人是否把旧消息当成当前状态
```

也可以画成表格：

| 系统段 | 我能看到的证据 | 可能故障 |
| --- | --- | --- |
| Local Input |  |  |
| ESP32 Read |  |  |
| Message Update |  |  |
| Serial Monitor |  |  |
| Human Interpretation |  |  |

### Debug Rules（调试规则）

本节调试只遵守三条规则：

1. 先看 `count` 是否变新。
2. 每次只改一处。
3. 修复后回到正常基准。

| 如果看到 | 优先判断 | 不要先做什么 |
| --- | --- | --- |
| `count` 停住 | 消息没有继续更新 | 不要先改状态标签或拔线 |
| `count` 增加但 `raw` 不变 | 输入读数可能没有变化 | 不要先换 Serial Monitor |
| `raw` 正常但 `status` 奇怪 | 状态标签或字段含义问题 | 不要先怀疑 USB 线 |
| 文字乱码 | 观察端速率问题 | 不要先改输入程序 |

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 教师只展示最后 5 行 Serial Monitor，你判断观察端是否还在更新。
2. 同伴说“最后一行写着 OK，所以一定正常”。你用 `count` 解释为什么还要检查新旧。
3. 设计一张纸面故障卡，但只能改变一处，并写出应该出现的证据。

挑战只迁移过期定位方法，不新增 LED、蜂鸣器、网页、Wi-Fi、云服务、第二块 ESP32 或 Raspberry Pi。

### Summary（总结）

请用自己的话完成四句话：

- 观察端过期的意思是：____。
- 我判断消息是否新鲜，先看：____。
- 如果 `count` 停住，最后一行状态可能是：____。
- 修复前我会先写下：____。

最后再看一遍本节模型：

```text
Local Input → ESP32 Read → Status Message Update → Serial Monitor → Human Interpretation
```

今天不是为了学习生产监控，而是学会一个最小调试习惯：观察端不可信时，先判断消息是不是新的，再判断状态内容是否正确。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能说明 `count` 持续增加表示观察端正在收到新消息。
- 学生能区分输入没有变化、输入读数没有变化和消息没有更新。
- 学生能根据 `count` 停住把默认故障定位到状态消息更新段。
- 学生能完成一次“预测 → 观察 → 定位 → 只修一处 → 恢复基准”的记录。
- 学生能画出过期观察端故障定位图。
- 学生能说明最后一行状态可能是旧消息，不能直接等同于当前输入。

## What Not To Teach（不教学内容）

本节不讲：

- 网页刷新、本地 AP、Wi-Fi 配网、无线通信或网络诊断。
- 云服务、数据库、账号、告警平台或生产级监控。
- 第二块 ESP32、多设备通信、远程服务器或手机推送。
- Raspberry Pi、Linux、PC 通用计算设备模型或本地服务。
- 串口缓冲区、USB 驱动细节、心跳协议、超时算法或复杂日志系统。
