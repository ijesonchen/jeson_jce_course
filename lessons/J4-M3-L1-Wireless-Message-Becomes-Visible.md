# J4-M3-L1 Wireless Message Becomes Visible（让无线消息变得可见）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 没有直接数据线时，一个设备发出的消息怎样被另一个设备看到 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 连接方式从两块板之间的直接线缆变成教师预配置的无线连接 |
| 主要产出 | 无线消息路径图、发送 / 接收日志对照表、连接状态检查点 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分发送端（Sender）、接收端（Receiver）、消息（Message）和连接状态（Connection Status）。
2. 说明 USB 线在本节主要负责供电、上传和观察日志，不是两块 ESP32 之间的消息通道。
3. 从发送端日志和接收端日志中找出同一条无线消息的证据。
4. 画出 `发送端状态 → 无线消息 → 连接状态 → 接收端读取 → 接收端日志`。
5. 当接收端没有新消息时，先检查发送端日志、消息内容、连接状态和接收端日志，而不是开始讲网络或更换硬件。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 准备两块 ESP32 DevKit 或课堂统一 ESP32 开发板，并贴上 `Sender`、`Receiver` 标签。
- 每块 ESP32 使用一根 USB 数据线独立供电。USB 线也用于上传程序和查看 Serial Monitor。
- 教师课前统一预烧录 `../references/teacher-artifacts/J4-M3-ESP-NOW-Log-Contract.md` 中定义的 ESP-NOW 本地无线示例：发送端每 1000 ms 发送一次带 `seq` 的 `STATE:ON`，接收端收到后打印同一个 `seq`。
- 教师课前确认 Arduino IDE 的 Board / Port 可用，Serial Monitor 使用 `9600`。
- 教师记录两块 ESP32 的端口号，准备一组已验证演示设备或一份发送 / 接收日志样例。
- 每组需要 2 个可用 USB 口，或使用教师预先验证过的 USB Hub。
- 本节不新增按钮、LED、传感器、网页、云服务、Raspberry Pi 或第三块设备。
- 本节不让学生选择无线协议，不修改无线配置，不比较 Wi-Fi、ESP-NOW、UDP、HTTP 或 MQTT。

### Fixed Experiment Setup（固定实验配置）

本节的默认最小实验是“两块 ESP32 + USB 供电 + 串口日志观察”。无线示例程序由教师预配置，学生主要完成观察、预测、记录和建模。

| 项目 | 固定选择 |
| --- | --- |
| 发送设备 | ESP32 DevKit，贴 `Sender` |
| 接收设备 | ESP32 DevKit，贴 `Receiver` |
| 设备间连接 | 教师预配置的点对点本地无线示例 |
| 供电方式 | 两块 ESP32 各自通过 USB 数据线供电 |
| 观察方式 | Serial Monitor，`9600` |
| 基准消息 | `seq=N STATE:ON`，其中 `seq` 是同一轮消息编号 |
| 学生修改边界 | L1 默认不修改程序，不改无线配置，不新增外接元件 |

教师必须在课前准备并验证一套无线 artifact：

| Artifact 项 | 固定要求 |
| --- | --- |
| 教师材料位置 | `../references/teacher-artifacts/J4-M3-ESP-NOW-Log-Contract.md` |
| 无线实现 | ESP-NOW broadcast filtered by `pairId`，学生不选择协议 |
| 发送端 sketch | `../references/teacher-artifacts/j4-m3-esp-now-sender/j4-m3-esp-now-sender.ino`，每 1000 ms 打印 `CONNECTION:READY seq=N` 和 `SENT:seq=N STATE:ON` |
| 接收端 sketch | `../references/teacher-artifacts/j4-m3-esp-now-receiver/j4-m3-esp-now-receiver.ino`，收到后打印 `RECEIVED:seq=N STATE:ON` |
| 连接状态语义 | `READY` 表示教师验证的本地 pair 正常；`NOT_READY` 表示教师演示或恢复状态 |
| 恢复步骤 | 先检查标签、USB、`9600`、`seq`，再由教师换回正常 sketch 或备用样机 |

最小关系图：

```mermaid
flowchart LR
  S[Sender ESP32<br/>状态 STATE:ON] -- wireless message<br/>seq=N STATE:ON --> R[Receiver ESP32]
  S -- USB log --> SL[Sender Log]
  R -- USB log --> RL[Receiver Log]
```

请特别指出：两块 ESP32 都可能插在同一台课堂 PC 上，但 PC 只是供电、上传和观察日志的工具。本节的消息不是通过 PC 中转。

### Parts and Fallback（器材与备用方案）

| 器材 / 工具 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 2 块，教师备用 1–2 块 | 发送端和接收端 |
| USB 数据线 | 每块 ESP32 1 根，每 5 组备用 1–2 根 | 供电、上传、观察日志 |
| 可用 USB 口或已验证 USB Hub | 每组 2 个可用口 | 同时给两块 ESP32 供电 |
| 课堂 PC / Arduino IDE | 每组或教师演示 1 台 | 打开 Serial Monitor，必要时上传预配置程序 |
| 角色标签纸 | 每组 2 张 | 标记 `Sender` 和 `Receiver` |
| 备用日志样例 | 教师准备 1 份 | 无线环境异常时保留模型观察 |

### Safety and Classroom Management（安全与课堂管理）

- 两块 ESP32 只使用 USB 供电，不使用外部电源或电池盒。
- 学生不连接两块 ESP32 的 `5V`、`VIN`、`3V3` 或 GND 线；本节没有板间数据线。
- 学生不修改无线配置，不现场配网，不输入 Wi-Fi 密码，不使用云服务。
- 教师给两个 Serial Monitor 窗口贴清楚标签：`Sender Log` 和 `Receiver Log`。
- 如果设备限制不能同时打开两个 Serial Monitor，教师按同一轮消息先展示 `Sender Log`，再展示 `Receiver Log`。
- 只有看到发送端和接收端两边证据，才进入最终判断。

### Dual-log Observation Protocol（双日志观察协议）

本节的核心证据来自两端日志。

| 证据位置 | 窗口标签 | 必须看到的文字 | 说明 |
| --- | --- | --- | --- |
| 发送端 | `Sender Log` | `CONNECTION:READY seq=N` | 课堂示例认为这一轮无线连接可用 |
| 发送端 | `Sender Log` | `SENT:seq=N STATE:ON` | 发送端准备并发出第 N 轮消息 |
| 接收端 | `Receiver Log` | `RECEIVED:seq=N STATE:ON` | 接收端读到同一轮消息 |

课堂中固定使用 `CONNECTION:READY` / `CONNECTION:NOT_READY` 和 `seq`。学生只用 `seq` 判断两端是否在说同一轮消息，不解释 ESP-NOW API。

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 回忆 J4-M2 | 10 分钟 | 复习一个设备的输出消息可以成为另一个设备的输入 |
| 认识无线实验配置 | 15 分钟 | 标出发送端、接收端、USB 观察窗口和无线消息路径 |
| 观察基准消息 | 20 分钟 | 在两端日志中找到同一条 `STATE:ON` |
| 记录与预测 | 15 分钟 | 判断如果发送端继续发，接收端应看到什么 |
| 建模与调试入口 | 20 分钟 | 画无线消息路径图并加入连接状态检查点 |
| 总结 | 10 分钟 | 用自己的话说明无线改变了什么、没有改变什么 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`没有直接数据线时，一个设备发出的消息怎样被另一个设备看到？`

J4-M2 中，两块 ESP32 之间有固定的 TX/RX/GND 连接。今天把这段直接线缆拿掉，改成教师课前准备好的本地无线示例。我们不学习无线协议，也不现场配网，只观察一件事：发送端发出的 `STATE:ON` 是否能在接收端变成可见日志。

### Fixed Message Path（固定消息路径）

本节主模型是：

```text
发送端状态 → 无线消息 → 连接状态 → 接收端读取 → 接收端日志
```

课堂中的对应关系是：

```text
Sender 中的 STATE:ON → 无线示例发送 seq=N STATE:ON → CONNECTION:READY seq=N → Receiver 收到消息 → RECEIVED:seq=N STATE:ON
```

### Micro Knowledge（微知识：无线改变的是连接方式）

它在本节课中的作用：帮助你把“无线”放回通信模型，而不是把它当成一门新的网络课。

无线消息仍然是一条消息。发送端要发什么，接收端会读到什么，双方仍然需要共同约定。变化的是中间的连接方式：两块板之间不再有 TX/RX/GND 数据线，而是通过教师预配置的本地无线示例交换消息。因为连接方式变了，调试时多了一个检查点：连接状态是否正常。

本节不展开：Wi-Fi 配网、ESP-NOW 机制、路由器、IP 地址、HTTP、MQTT、加密、云平台。

### Task 1（任务一：给系统角色贴标签）

先不要改程序。请在实验台上指出：

| 角色 | 这节课中是谁 | 我怎么认出来 |
| --- | --- | --- |
| 发送端 |  |  |
| 接收端 |  |  |
| 消息 |  |  |
| 发送端观察窗口 |  |  |
| 接收端观察窗口 |  |  |
| USB 线的作用 |  |  |

讨论：

- 两块 ESP32 都插着 USB，为什么还说它们之间没有直接数据线？
- 如果只看 PC 窗口，怎样避免把 PC 误认为接收端？

### Task 2（任务二：观察基准无线消息）

教师已经把完整无线示例程序上传到两块 ESP32。学生只需要看懂这几个可见证据，不需要学习无线初始化代码。

发送端日志应类似：

```text
ROLE:SENDER
CONNECTION:READY seq=1
SENT:seq=1 STATE:ON
```

接收端日志应类似：

```text
ROLE:RECEIVER
RECEIVED:seq=1 STATE:ON
```

记录同一轮消息：

| 观察点 | 我看到什么 |
| --- | --- |
| 发送端角色是否正确 |  |
| 接收端角色是否正确 |  |
| 发送端是否出现 `CONNECTION:READY seq=1` |  |
| 发送端是否出现 `SENT:seq=1 STATE:ON` |  |
| 接收端是否出现 `RECEIVED:seq=1 STATE:ON` |  |
| 两端 `seq` 是否相同 |  |
| 两端消息是否一致 |  |

如果接收端先出现日志，也可以先记录接收端。教师再展示同一轮发送端日志。不要只凭一个窗口判断无线通信已经成立。

### Task 3（任务三：把有线模型迁移到无线模型）

比较 J4-M2 和今天的实验：

| 场景 | 发送端 | 接收端 | 连接方式 | 观察证据 |
| --- | --- | --- | --- | --- |
| J4-M2 Device to Device |  |  | TX/RX/GND 线 | `SENT:` / `RECEIVED:` |
| J4-M3-L1 Wireless |  |  | 教师预配置本地无线示例 | `SENT:seq=N` / `CONNECTION:... seq=N` / `RECEIVED:seq=N` |

思考：

- 哪些部分没有变？
- 哪一段变成了无线连接？
- 为什么调试链路里现在要加入连接状态？

### Task 4（任务四：先预测，再看下一轮消息）

发送端会继续发同一条 `STATE:ON`。在看下一轮接收端日志前，先预测：

| 发送端下一轮日志 | 我预测接收端下一轮日志 | 实际接收端日志 | `seq` 是否一致 | 是否一致 |
| --- | --- | --- | --- | --- |
| `SENT:seq=2 STATE:ON` |  |  |  |  |

如果预测不一致，不要马上改设置。先检查是不是看错了窗口、两端 `seq` 不同，或没有看到连接状态。

### Model（建模）

请补完整本节的无线消息路径图：

```text
Sender 状态 __________
  ↓
无线消息 __________
  ↓
连接状态 __________
  ↓
Receiver 读到 __________
  ↓
Receiver 日志 __________
```

也可以画成一行：

```text
Sender State → Wireless Message → Connection Status → Receiver Read → Receiver Log
```

今天的关键不是无线有多神奇，而是：连接方式变了，消息约定和发送 / 接收模型仍然存在。

### Debug（调试）

如果接收端没有看到预期消息，按下面顺序检查：

```text
发送端日志 → 消息内容 → 连接状态 → 接收端日志 → 接收端解释
```

| 检查点 | 学生先看什么 | 何时请教师确认 |
| --- | --- | --- |
| 发送端日志 | 是否出现 `SENT:seq=N STATE:ON` | 如果发送端没有日志或端口不确定 |
| 消息内容 | 发送端发的是不是 `STATE:ON` | 如果消息文字和预期不同 |
| 连接状态 | 是否出现 `CONNECTION:READY seq=N` | 如果连接状态不是正常值 |
| 接收端日志 | 是否出现 `RECEIVED:seq=N STATE:ON` 且 `seq` 相同 | 如果窗口空白、标签不清或轮次不同 |
| 接收端解释 | L1 只确认收到，不改解释规则 | 如果教师确认收到但日志格式异常 |

不要把所有问题都叫作“网络坏了”。本节只使用“发送端、消息、连接状态、接收端、解释规则”这几个可观察位置。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 教师只展示 `Receiver Log`，请你判断发送端刚才可能发了什么。
2. 在模型图上圈出“无线连接”这一段，并写下它和 J4-M2 的有线连接有什么不同。
3. 写出如果连接状态不是正常值，你会先看哪两个证据。

挑战不新增按钮、LED、网页、云服务或第三块设备。

### Summary（总结）

请完成三句话：

- 本节的发送端是：____。
- 本节的接收端是：____。
- 无线改变的是：____，没有改变的是：____。

最后再看一遍本节模型：

```text
Sender State → Wireless Message → Connection Status → Receiver Read → Receiver Log
```

无线通信不是新的魔法。它仍然是一个系统把状态写成消息，另一个系统收到并解释消息。只是中间连接方式从直接线缆变成了无线连接，所以调试时要多看连接状态。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出发送端、接收端、无线消息和两个日志窗口。
- 学生能说明 USB 线的作用是供电、上传和观察日志，不是两块 ESP32 之间的消息通道。
- 学生能记录同一轮的 `SENT:seq=N`、`CONNECTION:... seq=N` 和 `RECEIVED:seq=N` 证据。
- 学生能把 J4-M2 的有线消息模型迁移到无线消息模型。
- 学生能画出 `Sender State → Wireless Message → Connection Status → Receiver Read → Receiver Log`。
- 学生在接收端没有消息时能提出至少两个分段检查点。

## What Not To Teach（不教学内容）

本节不讲：

- Wi-Fi 配网、路由器设置、IP 地址、HTTP、MQTT、网页、云服务或公网访问。
- ESP32 无线 API、协议细节、加密、安全认证或多设备组网。
- 按钮、LED、传感器、蜂鸣器、显示屏或新的外接元件。
- Raspberry Pi、Linux、PC 通用计算设备模型。
- 生产级可靠传输、重试机制、握手或复杂网络诊断。
