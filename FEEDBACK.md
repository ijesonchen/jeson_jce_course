# Feedback Guide（反馈指南）

感谢阅读或试用 `Junior Computer Engineering`。当前目标是通过 Open Pilot / Public Feedback Release 收集真实反馈，用于后续 post-pilot revision。

反馈请尽量具体、可定位、可复现。不要只写“很好”或“不清楚”，而是说明你读到哪里、怎么使用、在哪里卡住、有什么证据。

Open Pilot 默认使用 GitHub Issues 收集结构化反馈；如果 GitHub Discussions 后续启用，可用于开放讨论。公开 issue 必须先脱敏，不提交学生个人信息、课堂照片视频、真实网络信息、账号、token、密钥或内部路径。

建议采用 issue-first：先提交脱敏反馈 issue。PR 可以作为 proposal，但不要直接提交包含学生材料、课堂记录或大范围课程改写的 PR。

## Remove Sensitive Information Before Submitting（提交前请先脱敏）

不要提交以下信息：

- 学生姓名、照片、视频、联系方式、学校 / 班级标识、精确位置。
- 学生原始作品、聊天记录、课堂录音录像。公开反馈只提交成人汇总后的观察和已脱敏片段；即使取得同意，也应优先走私有渠道和明确的数据保留规则。
- Wi-Fi 密码、AP 名称、IP、MAC、设备序列号。
- 私有仓库路径、真实内部路径、账号、token、密钥或未脱敏截图。
- 含有未成年人可识别信息的原始课堂材料。

如果反馈来自 12-18 岁学生，请由成人汇总、检查和脱敏后提交。公开 issue 中优先使用年龄段，例如 `12-14`、`15-18`，不要写具体身份。

## Feedback Types（反馈类型）

| 类型 | 适合内容 |
| --- | --- |
| 阅读反馈 | 入口、课程定位、Overview、Blueprint、文档地图是否清楚 |
| 教师备课反馈 | 硬件准备、Quickstart、Lesson 顺序、教师预检查、材料缺口 |
| 课堂 / 小范围试跑反馈 | 学生卡点、课堂耗时、实验复现、教师兜底点 |
| 硬件 / 安全反馈 | 接线、电源、电平、模块兼容、故障表现、安全边界 |
| 文档修正建议 | 错字、链接、术语、表格、表达不清、遗漏说明 |
| 贡献建议 | 小范围 PR、issue、改写建议或后续扩展想法 |

## Feedback Template（反馈模板）

提交反馈时可以复制下面模板。

```markdown
## 反馈摘要（Feedback Summary）

- 一句话说明：
- 反馈类型：阅读 / 备课 / 试跑 / 硬件安全 / 文档修正 / 贡献建议
- 严重程度：Blocker / Major / Minor / Question

## 使用者背景（User Background）

- 反馈者角色：教师 / 助教 / 家长 / 学生经成人协助 / 工程师 / 课程设计者 / 其他
- 学生年龄段：12-14 / 15-18 / 成人自学 / 未涉及学生
- 学生基础：Scratch / Python / C++ / JavaScript / 图形化机器人 / 无明显编程基础 / 其他
- 硬件经验：无 / 少量 Arduino 或 micro:bit / ESP32 / 机器人套件 / 其他

## 使用场景（Use Scenario）

- 使用方式：只读 review / 教师备课走查 / Maintainer 陪同试跑 / 独立教师试用 / 自学复现
- 使用范围：Journey / Mission / Lesson ID，例如 J2-M1-L1
- 预计或实际时长：
- 参与人数或分组方式：
- 是否真实学生参与：是 / 否

## 环境与材料（Environment and Materials）

- 操作系统：
- Arduino IDE 版本：
- ESP32 板型或开发板名称：
- 传感器 / 模块：
- USB 线 / Hub 情况：
- 是否使用 teacher artifacts：
- 是否使用 J4 / J5 双板、无线、本地浏览器或通信路径：

## 完成状态（Completion Status）

- 准备完成但未上课 / 完成 setup / 完成部分 Lesson / 完整跑通 / 开始前阻塞 / 课堂中阻塞
- 阻塞位置：文档路径、Mission / Lesson、步骤、表格或代码片段
- 阻塞类型：导航 / 概念 / 接线 / 上传 / 串口观察 / teacher artifact / 时间 / 安全 / 表达 / 其他

## 可观察证据（Observable Evidence）

- 期望结果：
- 实际结果：
- 可脱敏日志或报错：
- 学生或教师具体困惑：
- 文件路径和行号：

## 安全与隐私（Safety and Privacy）

- 是否出现安全疑问或险情：
- 是否存在隐私风险：
- 是否已脱敏：是 / 否

## 建议修改（Suggested Changes）

- 希望补充什么：入口说明 / checklist / 图示 / fallback 日志 / 硬件替代 / 术语解释 / 缩短 Lesson / 其他
- 建议优先级：
- 是否愿意进一步复测：
```

## Severity Definitions（严重程度定义）

| 等级 | 含义 |
| --- | --- |
| Blocker | 无法开始、无法完成核心实验、存在明显安全或隐私风险 |
| Major | 需要教师明显额外解释或兜底，否则大概率影响试用 |
| Minor | 表述、链接、格式、局部说明可以改进，但不阻断使用 |
| Question | 需要 Maintainer 判断方向或范围，不一定是问题 |

## Hardware / Safety Feedback Details（硬件 / 安全反馈说明）

涉及硬件时，请尽量说明：

- 实际供电方式。
- GPIO、电阻、传感器、模块和接线方式。
- 是否使用 5V 信号、外部电源、大电流负载、舵机、继电器、显示屏或音频功放。
- HC-SR04 Echo 是否已经分压或转换。
- 教师是否预检查 Board / Port / Serial Monitor / known-good 日志。
- 学生是否被要求随机改线、改电源或排查复杂无线 / 网络问题。

这些信息能帮助 Maintainer 判断是文档问题、硬件兼容问题，还是超出 Foundation 默认边界。
