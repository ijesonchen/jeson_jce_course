# Teacher Trial Guide（教师试用指南）

本文档给准备试跑 `Junior Computer Engineering` 的教师 / 助教使用。它不是完整教案包，而是一次小范围 Pilot trial 的备课、执行和复盘指南。

## Prerequisites（使用前提）

默认试用对象为 12-18 岁中学生。学生可以有 Scratch、Python、C++、JavaScript、图形化机器人或类似经验，但不假设具备电子电路、ESP32、Arduino IDE、通信协议或系统调试经验。

教师试用前先读最小集合，不需要一次读完整仓库。

| 类型 | 文件 | 何时读 |
| --- | --- | --- |
| 必读 | 本次目标 Lesson、`docs/05-Teacher-Trial-Guide.md`、`FEEDBACK.md` | 每次课堂试跑前 |
| 必读 | `docs/03-Hardware-Kit.md` 中与目标 Lesson 相关的器材和安全边界 | 涉及硬件时 |
| 必读 | `docs/04-ESP32-Arduino-IDE-Quickstart.md` 的 smoke test | 第一次使用某台电脑 / 开发板时 |
| 参考 | `PILOT_USE_GUIDE.md`、`COURSE_STATUS.md` | 选择试用模式或判断阶段边界时 |
| 参考 | `OPEN_PILOT.md`、`CONTRIBUTING.md`、`LICENSE`、`THIRD_PARTY_NOTICES.md` | 公开发布、反馈或贡献上下文需要时 |

## Student Scaffolding Options（学生脚手架选择）

| 学生画像 | 推荐范围 | 教师脚手架 | 学生主要动作 |
| --- | --- | --- | --- |
| 12-14 岁 / 无硬件经验 | J1 / J2 单板 Lesson | 电路预搭好或逐步确认，不要求现场安装环境 | 观察、记录、修改一个明确变量 |
| 12-14 岁 / 少量图形化编程经验 | J1 / J2 单板 Lesson 或 EX Mission | 提供半成品代码和接线检查卡 | 读日志、填表、解释现象 |
| 15-18 岁 / 有文本编程经验 | J1-J3 Lesson | 允许修改一个变量、阈值或消息字段 | 做预测、改一处、解释结果 |
| 15-18 岁 / 有硬件或竞赛经验 | J3 或低复杂度 J4 / J5 dry run | 教师提供 known-good artifact 和 fallback | 比较日志、定位一个可控故障 |
| 任意年龄首次接触 J4 / J5 | J4 / J5 教师演示或强脚手架试跑 | 设备角色、artifact、日志和 fallback 全部由教师预设 | 观察消息、状态或系统证据 |

如果学生基础差异很大，按经验较少的一组设计默认流程，把扩展挑战留给进度快的小组。

## Recommended Trial Modes（推荐试用方式）

第一次不要试完整课程。建议从下面三种方式选一种。

| 方式 | 目标 | 推荐范围 | 适合情况 |
| --- | --- | --- | --- |
| 教师备课走查 | 验证文档能否支持备课 | 1 个 Mission 或 1-3 个 Lesson | 尚未确定是否带学生试跑 |
| 教师单人 dry run | 验证硬件、上传、日志和 fallback | 1 节 Lesson | 准备第一次课堂试跑 |
| 小组试跑 | 验证学生卡点和课堂节奏 | 1 节 Lesson 或一个短片段 | 有教师 / 助教现场兜底 |

如果学生硬件经验少，优先选择 J1 / J2 单板 Lesson。J4 / J5 试用前必须确认 teacher artifacts、角色标签、known-good 日志和 fallback。

## Choosing Trial Scope（试用范围选择）

| 想验证的问题 | 推荐 Lesson | 主要风险 |
| --- | --- | --- |
| 学生能否理解程序让输出可见 | `lessons/J1-M1-L1-Make-Light-Visible.md` | LED 极性、电阻、上传和引脚不一致 |
| 学生能否理解声音是输出 | `lessons/J1-M2-L1-Make-Sound-Audible.md` | 2-pin / 3-pin 蜂鸣器接法混淆 |
| 学生能否理解按钮是输入 | `lessons/J2-M1-L1-Button-as-Signal.md` | 按钮接线、按下状态、串口观察 |
| 学生能否理解光线变成读数 | `lessons/J2-M2-L1-Light-Becomes-a-Number.md` | 读数方向、环境光、遮挡方式 |
| 学生能否理解规则改变行为 | `lessons/J3-M1-L1-Rule-Changes-Behavior.md` | 规则和代码之间的对应关系 |
| 学生能否理解 exploration 支线入口 | 任一 `lessons/J*-EX-M*-L1-*.md` | 容易被误解为完整项目链 |

一次试用只选 1-2 个核心问题。不要同时验证硬件、课程结构、通信、系统集成和完整学习效果。

## 30-Minute Pre-class Check（课前 30 分钟检查）

| 检查项 | 完成标准 |
| --- | --- |
| 电脑和 Arduino IDE | 能打开 Arduino IDE，已安装 ESP32 board package |
| 开发板 | Board / Port 可见，能上传最小 Blink 或目标 Lesson sketch |
| Serial Monitor | 波特率正确，能看到目标 Lesson 的预期日志 |
| USB 线 | 使用数据线，不只使用充电线 |
| 器材 | 每组器材和备用件已按 `docs/03-Hardware-Kit.md` 准备 |
| 接线 | 教师已用目标 Lesson 的默认接法跑通过 |
| Fallback | 至少准备一个 known-good 板、known-good 线、known-good 代码 |
| 反馈 | 已准备记录表，不记录学生可识别信息 |

如果课前无法跑通教师版本，不进入学生试跑。先把问题记录为备课反馈。

## Conditions for Student Trial（进入学生试跑的条件）

只有同时满足以下条件，才进入学生试跑：

- 每台学生或小组电脑已安装 Arduino IDE 和 ESP32 board package。
- 目标 sketch 已打开或已预先上传到 known-good 开发板。
- Board / Port 已由教师或助教确认。
- Serial Monitor 已确认能看到目标 Lesson 的预期日志。
- 目标硬件已经预搭好，或教师已经逐组检查过接线。
- 每组有可替换的 known-good USB 线，教师至少有一套 known-good 备用板。
- 本次试跑不包含现场安装驱动、现场搜索库、现场更换供电或复杂无线排障。

60 分钟试跑只适合已经完成上述所有条件的课堂。90 分钟试跑最多允许一个 setup 任务，例如确认 Board / Port 或打开 Serial Monitor；如果还需要安装环境，应改为教师 dry run 或备课走查。

## Classroom Timing Suggestions（课堂节奏建议）

### 60-minute Trial Run（60 分钟试跑）

| 时间 | 教师动作 | 学生活动 |
| --- | --- | --- |
| 0-10 分钟 | 说明今天只验证一个系统关系 | 观察现象，写预测 |
| 10-25 分钟 | 发放预检查过的硬件或半成品 | 对照 Lesson 完成最小实验 |
| 25-40 分钟 | 引导观察日志 / 现象 | 记录实际结果和异常 |
| 40-50 分钟 | 组织一次小修改或小挑战 | 只改变一个变量 |
| 50-60 分钟 | 收集卡点和总结模型 | 用一句话解释系统关系 |

### 90-minute Trial Run（90 分钟试跑）

| 时间 | 教师动作 | 学生活动 |
| --- | --- | --- |
| 0-10 分钟 | 现象引入和安全边界 | 写预测 |
| 10-30 分钟 | 分发硬件，确认接线和上传 | 完成最小系统 |
| 30-50 分钟 | 指导观察和记录证据 | 读日志 / 看现象 / 填表 |
| 50-70 分钟 | 引导调试一个常见故障 | 定位一个可控问题 |
| 70-85 分钟 | 小挑战或模型迁移 | 解释变量改变后的结果 |
| 85-90 分钟 | 收口反馈 | 写下最困惑的一点 |

如果时间不足，优先保留预测、实验、观察、模型总结。删减扩展挑战，不删安全说明和反馈记录。

## Teacher Responsibilities（教师负责什么）

教师应控制：

- 电源选择和接线安全。
- ESP32 Board / Port / Serial Monitor 的基础配置。
- 5V / 3.3V 边界，尤其是 HC-SR04 Echo、舵机、外部电源和大电流模块。
- J4 / J5 的 teacher artifacts、角色标签、known-good 日志和 fallback。
- 公开反馈的脱敏。

学生可以负责：

- 观察现象。
- 修改 Lesson 中明确允许修改的变量。
- 记录输入、输出、日志和异常。
- 用图、表或语言解释模型。
- 提出下一步想验证的问题。

学生不负责：

- 随机换电源。
- 随机改复杂接线。
- 排查无线网络、浏览器服务或系统环境。
- 处理未解释的库安装和底层协议问题。

## J4 / J5 Extra Checks（J4 / J5 额外检查）

如果试用 J4 / J5，课前额外确认：

| 检查项 | 完成标准 |
| --- | --- |
| 设备角色 | Sender / Receiver / Controller / Observer 标签清楚 |
| teacher artifact | sketch、contract 或半成品路径可找到 |
| known-good 日志 | 教师能展示正常发送、接收或状态显示 |
| fallback | 至少有文本日志 fallback，不依赖现场临时排查无线 |
| 学生权限 | 学生只改被允许的消息、状态或观察项 |

J4 / J5 的目标是观察通信和系统关系，不是训练学生现场配置网络或排查底层协议。

## Trial Record Template（试用记录模板）

```markdown
## 试用范围（Trial Scope）

- 日期：
- 教师 / 助教：
- 使用模式：备课走查 / dry run / 小组试跑 / 独立教师试用
- Lesson：
- 学生年龄段：12-14 / 15-18 / 未涉及学生
- 人数 / 分组：

## 课前检查（Pre-class Check）

- Arduino IDE / ESP32 board package：
- Board / Port：
- Serial Monitor：
- 目标硬件：
- known-good 代码 / 日志：
- fallback：

## 课堂观察（Classroom Observation）

- 实际用时：
- 完成状态：
- 学生最先卡住的位置：
- 教师必须兜底的位置：
- 硬件 / 安全问题：
- 隐私 / 反馈风险：

## 复盘判断（Retrospective Judgment）

- 建议修正文档：
- 建议修正 Lesson：
- 建议补 teacher artifact：
- 可以保持不变：
```

## After Trial（试用后）

试用后不要直接扩大范围。先把记录整理成 `FEEDBACK.md` 模板中的结构化反馈，并标注严重程度：

- Blocker：无法开始、无法完成核心实验、存在安全或隐私风险。
- Major：需要教师明显额外解释或兜底，否则影响试用。
- Minor：表述、链接、格式、局部说明可改进。
- Question：需要 Maintainer 判断方向或范围。

Maintainer 应根据证据决定是否进入 post-pilot revision，而不是根据一次试用的主观印象立即扩写课程。
