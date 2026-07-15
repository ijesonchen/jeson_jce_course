# J4-M4-L2 Local Device Interprets Control（本地设备解释控制）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 本地设备怎样解释控制消息并改变输出 |
| 唯一主要新变量 | 本地解释规则决定输出行为 |
| 主要产出 | 端到端链路图、解释规则表、ON / OFF 预测记录 |

本节复用 L1 的教师预配置本地网页按钮和本地 ESP32。学生只观察或调整教师指定的解释标签，不改网页、不改 Wi-Fi、不改输出接线。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：本地设备收到 `LED:ON` 后，为什么会让 LED 亮？

控制消息到了本地设备后，还要经过解释规则。认识的消息会改变输出，不认识的消息不应该乱改输出。

### Task 1（任务一：填写解释规则表）

| 控制消息 | 本地解释 | 输出结果 |
| --- | --- | --- |
| `LED:ON` | `KNOWN_CONTROL` | LED 亮 |
| `LED:OFF` | `KNOWN_CONTROL` | LED 灭 |
| `LED:BLINK` | `NO_MATCH` | 不改变 |

### Task 2（任务二：观察 ON / OFF 两轮证据）

| `seq` | `CONTROL` | `LOCAL_RECEIVE` | `INTERPRET` | `LOCAL_OUTPUT` |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |

### Task 3（任务三：画端到端链路）

```text
Remote Button -> CONTROL -> LOCAL_RECEIVE -> INTERPRET -> LOCAL_OUTPUT
```

用自己的话说明：

```text
控制消息到了本地设备之后，还需要 ________ 才能改变输出。
```

## Assessment Signals（评估信号）

- 学生能说明解释规则在本地设备上发生。
- 学生能区分收到消息和执行输出。
- 学生能用 `INTERPRET:seq=N` 判断消息是否被认识。

## What Not To Teach（不教学内容）

本节不讲网页代码、路由实现、无线配置、账号权限、生产安全或复杂网络诊断。
