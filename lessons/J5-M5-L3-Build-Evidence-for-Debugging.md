# J5-M5-L3 Build Evidence for Debugging（为调试建立证据）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 项目失败时，怎样留下证据知道坏在哪一段 |
| 唯一主要新变量 | 每一段都要有可观察调试证据 |
| 主要产出 | 调试计划、证据字段表、单故障记录 |

本节可以进入搭建或半成品测试，但目标不是作品外观，而是证据。学生要证明输入、规则 / 状态、输出 / 反馈都能被观察。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`项目不动时，我怎样知道是哪一段不对？`

```text
Input Evidence -> Rule / State Evidence -> Output Evidence -> Human Feedback
```

### Task 1（任务一：设计证据字段）

| 系统段 | 我的证据 | 在哪里看到 |
| --- | --- | --- |
| Input |  | Serial Monitor / LED / 其他已验证方式 |
| Rule / State |  | Serial Monitor 字段 |
| Output / Feedback |  | LED / 声音 / Serial 字段 |
| Update / Freshness |  | `count` 或时间顺序 |

推荐 Serial Monitor 格式：

```text
count=12 input=ACTIVE state=NEEDS_ATTENTION output=ON
```

### Task 2（任务二：写调试计划）

| 如果现象是... | 先看哪一段证据 | 不要同时改什么 |
| --- | --- | --- |
| 没有输入变化 | `input=` | 不改输出硬件 |
| 输入正常但规则不对 | `state=` | 不改接线 |
| 状态正常但反馈不对 | `output=` 和实际反馈 | 不改输入规则 |
| 显示停住 | `count=` | 不猜测云或网页问题 |

### Task 3（任务三：做一张单故障记录）

| 项目 | 记录 |
| --- | --- |
| 我测试的项目 |  |
| 故障现象 |  |
| 我预测正常证据 |  |
| 实际证据 |  |
| 我定位的问题段 | 输入 / 规则 / 输出 / 更新 |
| 我只修改或请求教师确认了哪一处 |  |
| 修复后证据 |  |

### Task 4（任务四：回到正常基准）

修复后必须重新记录一轮完整证据：

```text
input -> state -> output -> feedback
```

如果只能靠猜，说明项目还缺调试证据，不是继续加功能的时候。

## Teacher Boundaries（教师边界）

教师负责确认供电、端口、基础接线和模板程序。学生只在已批准的模板内修改一处规则、标签或输出说明。硬件接线问题需要断开 USB 后由教师确认。

## Assessment Signals（评估信号）

- 学生能为每个系统段设计一个可观察证据。
- 学生能先定位再修改，而不是同时改多处。
- 学生能用修复前后证据证明项目回到正常基准。

## What Not To Teach（不教学内容）

本节不追求外观包装，不讲生产级日志、数据库、云监控、网页刷新、Linux 服务、Raspberry Pi、AI 或复杂可靠性。
