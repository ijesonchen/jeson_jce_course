# v0.5 Open Pilot Trial Package（公开试用包）

本目录是 `v0.5-open-pilot` 的试用包 manifest。它不复制 Lesson 正文，而是把一次小范围试用需要阅读、准备、执行和反馈的文件集中列出。

## Package Positioning（包定位）

| 项目 | 内容 |
| --- | --- |
| 包版本 | `v0.5-open-pilot` |
| 适用阶段 | Ready for pilot / Open Pilot 公开反馈 |
| 默认硬件 | ESP32 + Arduino IDE |
| 使用方式 | 只读 review、教师备课走查、教师 dry run、小范围学生试跑 |
| 当前不是 | 稳定版、完整教师包、整卷课程压缩包 |

## Files to Use（使用文件）

| 类型 | 文件 | 何时使用 |
| --- | --- | --- |
| 课堂试跑必读 | `docs/05-Teacher-Trial-Guide.md`、目标 Lesson、`FEEDBACK.md` | 准备和复盘一次试跑 |
| 硬件必读 | `docs/03-Hardware-Kit.md` 中目标器材部分、`docs/04-ESP32-Arduino-IDE-Quickstart.md` smoke test | 第一次使用设备或更换硬件时 |
| 范围参考 | `PILOT_USE_GUIDE.md`、`COURSE_STATUS.md`、`DOCUMENTATION_MAP.md` | 选择试用模式和确认阶段边界时 |
| 阅读 review | `README.md`、`docs/00-Course-Overview.md`、`docs/01-Blueprint.md`、`OPEN_PILOT.md` | 只读 review 或课程定位评估时 |
| 发布 / 贡献上下文 | `CONTRIBUTING.md`、`LICENSE`、`THIRD_PARTY_NOTICES.md` | 提交 PR、讨论许可或公开范围时 |

## Recommended Trial Options（推荐试用方案）

一次只选一个方案。不要第一次试用就跑完整课程。

### Read-only Review（方案 A：只读评审）

目标：判断外部读者能否理解课程入口和完成态。

阅读范围：

- `README.md`
- `DOCUMENTATION_MAP.md`
- `docs/00-Course-Overview.md`
- `docs/01-Blueprint.md`
- `OPEN_PILOT.md`
- `FEEDBACK.md`

产出：一条脱敏 issue 或内部记录，说明入口、范围、术语和公开反馈边界是否清楚。

### Teacher Dry Run（方案 B：教师干跑）

目标：验证硬件准备、上传、串口观察和 fallback。

推荐从以下 Lesson 选择 1 节：

- `lessons/J1-M1-L1-Make-Light-Visible.md`
- `lessons/J1-M2-L1-Make-Sound-Audible.md`
- `lessons/J2-M1-L1-Button-as-Signal.md`
- `lessons/J2-M2-L1-Light-Becomes-a-Number.md`

产出：教师试用记录，包含 Board / Port、Serial Monitor、known-good 日志、硬件卡点和需要补充的说明。

### Small Student Trial（方案 C：小范围学生试跑）

目标：验证学生是否能在教师脚手架下完成一个小闭环。

推荐范围：

- 选 1 节 J1 / J2 / J3 Lesson。
- 60-90 分钟；60 分钟只适合无安装、预搭好硬件和已验证 Board / Port 的课堂；90 分钟最多允许一个轻量 setup 任务，例如教师带领确认 Board / Port 或打开 Serial Monitor。
- 1-4 组学生。
- 教师预先跑通过同一套硬件。
- 每组电脑已安装 Arduino IDE 和 ESP32 board package。
- 目标 sketch 已打开或已预先上传到 known-good 开发板。
- Serial Monitor 已验证能看到预期日志，或在 90 分钟试跑的唯一 setup 任务中由教师带领确认。
- 如果还需要安装环境、搜索库、排查 USB 线、重新接线或更换供电，本次只能算教师 dry run 或备课走查。

产出：学生卡点、用时、教师兜底点和安全 / 隐私风险记录。

### Single-lesson EX Trial（方案 D：EX 单节探索试跑）

目标：验证 EX Mission 是否能作为支线试读 / 试跑入口。

可选范围：

- `lessons/J1-EX-M1-L1-Output-Pattern-Becomes-a-Secret-Signal.md`
- `lessons/J1-EX-M2-L1-Buzzer-Pattern-Becomes-a-Recognizable-Cue.md`
- `lessons/J2-EX-M1-L1-Light-Reading-Becomes-a-Map.md`
- `lessons/J2-EX-M2-L1-Distance-Reading-Becomes-a-Position-Clue.md`
- `lessons/J3-EX-M1-L1-X-Axis-Becomes-a-Direction.md`
- `lessons/J3-EX-M2-L1-One-Key-Becomes-a-Decision.md`

`J4-EX` 和 `J5-EX` 不直接进入本方案。若要试跑 J4 / J5 exploration Lesson，先按 `docs/05-Teacher-Trial-Guide.md` 的 J4 / J5 额外检查执行；若涉及通信、无线或本地控制，还必须使用方案 E。

产出：判断 EX Mission 是否适合作为兴趣支线入口。

### Artifact-backed J4 Dry Run（方案 E：有预配置材料支撑的 J4 干跑）

目标：验证已有 teacher artifacts 支撑的通信、无线或本地控制 Lesson 的教师准备边界。

当前可选范围只限：

- `J4-M3` ESP-NOW log contract：
  - `references/teacher-artifacts/J4-M3-ESP-NOW-Log-Contract.md`
  - `references/teacher-artifacts/j4-m3-esp-now-sender/j4-m3-esp-now-sender.ino`
  - `references/teacher-artifacts/j4-m3-esp-now-receiver/j4-m3-esp-now-receiver.ino`
- `J4-M4` local remote control contract：
  - `references/teacher-artifacts/J4-M4-Local-Remote-Control-Contract.md`
  - `references/teacher-artifacts/j4-m4-local-remote-control/j4-m4-local-remote-control.ino`

J5 高复杂度 Lesson 暂不纳入本方案，除非先补齐对应 teacher artifact、known-good log 和 fallback。

仅在以下条件满足时使用：

- 使用上述 artifact-backed Lesson 之一。
- Sender / Receiver / Controller / Observer 角色标签清楚。
- known-good 日志已准备。
- fallback 路径已准备。
- 教师能独立完成 dry run。
- 学生只观察、记录或修改教师明确授权的一个变量。

产出：teacher artifact 缺口、日志证据、学生权限边界和现场 fallback 评估。

## Hardware Prep Checklist（硬件准备清单）

| 项目 | 检查 |
| --- | --- |
| ESP32 | 板型确认，能上传最小程序 |
| USB 线 | 数据线可用，备用线可用 |
| Arduino IDE | ESP32 board package 已安装 |
| Serial Monitor | 波特率与 Lesson 一致 |
| 基础器材 | LED、电阻、按钮、蜂鸣器、光敏、超声波、杜邦线、面包板按目标 Lesson 准备 |
| HC-SR04 超声波 | 用于目标 Lesson 时，Trig → GPIO 5；Echo 必须经教师预制分压 / 电平转换后接 GPIO 19；禁止 Echo 直接接 ESP32 GPIO；每组提前准备好分压电阻或转换模块 |
| 蜂鸣器 | 教师预选并实测一种固定接法：3.3V-compatible、GPIO-safe current 的 2-pin active buzzer，或 3-pin active buzzer module；3-pin module 的 VCC 接 ESP32 3V3；高电流、无规格或未知模块不进入学生默认试用，需教师预制驱动接口 |
| 安全边界 | 不让学生随机改电源；不把 5V 信号直接接 ESP32 GPIO；不直接驱动大电流负载 |
| 备用件 | 至少准备 known-good 板、线、核心模块和代码 |

具体器材以 `docs/03-Hardware-Kit.md` 为准。

## Feedback Deliverables（反馈交付物）

一次试用结束后，至少形成一份脱敏反馈：

- 使用方案：A / B / C / D / E。
- 目标文件和 Lesson ID。
- 学生年龄段和基础。
- 实际完成状态和用时。
- 主要卡点和证据。
- 安全或隐私风险。
- 建议修订项。

公开反馈按 `FEEDBACK.md` 模板提交。来自真实学生的反馈必须由成人汇总和脱敏。

## Explicitly Out of Scope（明确不包含）

- 不包含完整教师包。
- 不包含完整 teacher artifact inventory。
- 不包含真实课堂照片、视频或学生原始材料。
- 不包含 Raspberry Pi、MicroPython、摄像头或复杂本地服务默认路线。
- 不授权修改 Frozen Decisions、许可证、公开范围或反馈渠道。

## Trial Package Completion Criteria（完成一次试用包使用的标准）

完成标准不是“课堂没有任何问题”，而是：

1. 试用方案明确。
2. 课前检查完成或明确记录未完成原因。
3. 试用过程产生了可复盘证据。
4. 反馈已脱敏并按模板整理。
5. Maintainer 可以据此判断下一步修订优先级。
