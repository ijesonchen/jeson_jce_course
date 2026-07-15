# J4-M4-L3 Trace a Failed Remote Control（追踪失败的远程控制）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 远程控制失败时，怎样沿链路找证据 |
| 唯一主要新变量 | 把失败拆成远程入口、控制消息、本地接收、解释规则和输出 |
| 主要产出 | 失败链路证据表、单故障定位图、修复前后记录 |

本节不学习网络排障。连接入口不可用时由教师处理或使用纸面日志样例；学生只做证据定位。

## Experiment Setup and Preconfiguration（实验配置与预配置）

- 复用 L1 / L2 的 teacher artifact。
- 教师准备正常基准和单故障日志。
- 学生每次只处理一张故障卡。

### Default Fault Cards（默认故障卡）

| 卡片 | 教师预设问题 | 可见证据 | 学生处理 |
| --- | --- | --- | --- |
| A | 远程入口没有产生动作 | 没有新 `REMOTE_ACTION` | 定位到远程入口，由教师恢复 |
| B1 | 控制消息文本未知 | `CONTROL:seq=N LED:BLINK` 与 `INTERPRET:seq=N NO_MATCH` | 定位到控制消息，由教师切回已验证消息 |
| B2 | 教师预设解释规则缺少一项 | 已知课堂消息仍出现 `NO_MATCH` | 定位到解释规则，由教师恢复预设规则 |
| C | 本地输出未跟随 | `KNOWN_CONTROL` 出现但 LED 不变 | 检查输出段或教师确认接线 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`远程按钮按了但本地输出没变，问题一定在网络吗？`

不一定。我们沿链路找证据：

```text
REMOTE_ACTION -> CONTROL -> LOCAL_RECEIVE -> INTERPRET -> LOCAL_OUTPUT
```

### Task 1（任务一：定位故障段）

| 证据段 | 是否出现 | 看到的 `seq` | 我的判断 |
| --- | --- | --- | --- |
| `REMOTE_ACTION` |  |  |  |
| `CONTROL` |  |  |  |
| `LOCAL_RECEIVE` |  |  |  |
| `INTERPRET` |  |  |  |
| `LOCAL_OUTPUT` |  |  |  |

### Task 2（任务二：完成修复记录）

| 项目 | 记录 |
| --- | --- |
| 故障卡编号 |  |
| 我定位的问题段 |  |
| 关键证据 |  |
| 我定位到哪一段，并请求教师恢复了哪一处 |  |
| 回到正常基准后的证据 |  |

### Debug Rules（调试规则）

1. 先找同一 `seq` 的证据。
2. 不把所有失败都叫作网络坏了。
3. 学生不配置 Wi-Fi、不改地址、不开发网页。
4. 连接入口问题由教师处理，学生只记录证据。

## Assessment Signals（评估信号）

- 学生能沿五段链路定位失败。
- 学生能区分未产生远程动作、未知消息、本地输出失败。
- 学生能说明为什么先看证据，再请求教师恢复对应段。

## What Not To Teach（不教学内容）

本节不讲 HTTP 调试、抓包、账号权限、云日志、路由器设置、生产安全、Raspberry Pi 或公网部署。
