# J4-M4-L1 Remote Button Sends a Message（远程按钮发送消息）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 远处按下按钮时，控制消息怎样出现 |
| 唯一主要新变量 | 远程动作被表达成控制消息 |
| 主要产出 | 控制消息表、远程动作到消息路径图、同轮日志证据 |

本节使用教师预配置的本地网页按钮入口。学生只按教师打开的 ON / OFF 按钮并观察日志，不开发网页、不配置 Wi-Fi、不输入密码、不处理地址。

## Experiment Setup and Preconfiguration（实验配置与预配置）

- 教师课前上传 `../references/teacher-artifacts/j4-m4-local-remote-control/j4-m4-local-remote-control.ino`。
- 教师打开或提供本地浏览器按钮入口。
- ESP32 本地接收端贴 `Local Receiver` 标签，LED 接 GPIO 23。
- Serial Monitor 固定 `9600`。
- 学生不修改程序，不改网络配置，不比较协议。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`远处按下按钮后，系统里先出现了什么？`

远程按钮不是直接点亮 LED。它先被表达成一条控制消息，例如 `LED:ON`。

```text
Remote Action -> Control Message -> Local Receive -> Interpret -> Local Output
```

### Task 1（任务一：观察基准 ON 动作）

教师按下或让学生按下 prepared ON 按钮。记录同一轮 `seq`。

```text
REMOTE_ACTION:seq=1 BUTTON=ON
CONTROL:seq=1 LED:ON
LOCAL_RECEIVE:seq=1 LED:ON
INTERPRET:seq=1 KNOWN_CONTROL
LOCAL_OUTPUT:seq=1 LED=ON
```

| 远程动作 | 控制消息 | 本地收到 | 本地解释 | 本地输出 | `seq` 是否同一轮 |
| --- | --- | --- | --- | --- | --- |
| ON |  |  |  |  |  |
| OFF |  |  |  |  |  |

### Task 2（任务二：画控制消息路径）

```text
Browser Button -> Control Message -> ESP32 Local Receiver -> Interpret -> LED Output
```

请写一句：

```text
远程按钮影响本地 LED，不是因为按钮直接连着 LED，而是因为 ________。
```

### Debug Hints（调试提示）

| 现象 | 先检查哪一段 |
| --- | --- |
| 没有 `REMOTE_ACTION` | 教师远程入口是否已经打开 |
| 有 `REMOTE_ACTION` 但没有 `CONTROL` | 教师 artifact 或日志样例需要确认 |
| 有 `CONTROL` 但 LED 不变 | 本地接收、解释或 LED 输出 |

## Assessment Signals（评估信号）

- 学生能区分远程动作和控制消息。
- 学生能用同一 `seq` 连接动作、消息和输出。
- 学生不会把网页按钮说成直接控制 LED 的电线。

## What Not To Teach（不教学内容）

本节不讲 HTML、HTTP 细节、Wi-Fi 配置、账号、云服务、公网访问、手机 App、Raspberry Pi 或网络安全。
