# Open Pilot / Public Feedback Release（公开试用 / 公开反馈发布）

本文档说明 `Junior Computer Engineering` 的公开反馈版发布边界。它不是推广页，也不是正式稳定版说明；它的作用是让外部读者、教师和工程教育同伴知道当前课程可以怎样试读、试跑、反馈，以及哪些事情还没有被批准。

## Current Positioning（当前定位）

| 项目 | 当前值 |
| --- | --- |
| release identity | `v0.5-open-pilot` |
| 当前课程阶段 | Ready for pilot |
| 公开发布状态 | Open Pilot / Public Feedback Release；以 GitHub clean snapshot 发布 |
| 公开平台 | GitHub public repo，以 clean snapshot 方式发布 |
| 许可证 | 课程文档 `CC BY-SA 4.0`；代码、sketch、脚本 `MIT` |
| 发布目标 | 以开源形式公开课程材料，并收集真实阅读、备课、试跑和复现反馈 |
| 当前不是 | 正式稳定版、完整教师包、线下推广材料、独立商业课程包 |

课程已经通过 Pilot readiness gate。最小 Pilot use 材料已准备，包含 `PILOT_USE_GUIDE.md`、`docs/05-Teacher-Trial-Guide.md` 和 `trial-packages/v0.5-open-pilot/README.md`。`teacher artifact inventory` 仍明确延后，不作为 ready-for-pilot 前置阻塞。本轮已确认采用 GitHub、`v0.5-open-pilot`、`CC BY-SA 4.0 + MIT` 和公开反馈路线；执行首次 GitHub 发布、打 tag、后续同步或更改公开范围前，Maintainer 仍需完成检查并遵守 Human release review。

## Completed Scope（已完成范围）

当前完成态以 `COURSE_STATUS.md` 为准。面向 Open Pilot 读者，可以简化理解为：

- J1-J5 主线 Lesson 已补齐。
- J1-J5 exploration Mission 已完成，可作为支线试读 / 试跑入口。
- 默认硬件与工具链为 ESP32 + Arduino IDE。
- Raspberry Pi、MicroPython、摄像头和复杂本地服务不进入 Foundation 默认主线。

## What This Public Feedback Should Validate（本次公开反馈想验证什么）

Open Pilot 关注真实使用证据，而不是扩大课程正文：

- 首次阅读者能否理解课程目标、结构和入口。
- 教师能否根据文档判断是否适合备课或试跑。
- 硬件清单、Quickstart 和 Lesson 的准备边界是否清楚。
- 12-18 岁中学生是否能在教师脚手架下理解核心工程模型。
- 哪些 Mission / Lesson 存在导航、接线、上传、串口观察、概念或耗时卡点。
- 哪些安全、隐私、硬件兼容或课堂组织风险需要提前标注。

## Suggested Use（建议使用方式）

如果要进入真实试用，先阅读 `PILOT_USE_GUIDE.md`；教师备课和课堂试跑使用 `docs/05-Teacher-Trial-Guide.md`；需要一个最小试用包清单时使用 `trial-packages/v0.5-open-pilot/README.md`。这些材料只定义小范围试用流程，不代表完整教师包已经完成。

| 方式 | 适合对象 | 建议范围 | 反馈重点 |
| --- | --- | --- | --- |
| 只读 review | 教师、课程设计者、工程师 | `README.md`、`DOCUMENTATION_MAP.md`、Overview、Blueprint、Hardware Kit | 结构是否清楚，定位是否准确，入口是否好找 |
| 教师备课走查 | 教师 / 助教 | 选 1-3 个 Mission，不要求真实学生试跑 | 备课路径、硬件准备、缺失检查项、教师无法判断的边界 |
| Maintainer 陪同小范围试跑 | 教师 + 少量学生 | 选定少量 Lesson | 学生卡点、时间消耗、硬件复现、教师兜底点 |
| 独立教师试用 | 有经验教师 | 不建议直接从全课程开始 | 需先确认试用范围、反馈模板、teacher artifacts 和安全预检查 |

如果试用范围包含 J4 / J5 的通信、无线、本地控制或系统集成 Lesson，教师需要额外确认对应 teacher artifacts、known-good 日志、角色标签和 fallback 路径。完整 teacher artifact inventory 仍可在公开反馈后再整理，但被试用的具体 Lesson 必须有足够的课前检查证据。

## Feedback Entry（反馈入口）

反馈请按 `FEEDBACK.md` 的模板提交。默认反馈入口是 GitHub Issues；如果 GitHub Discussions 后续启用，可作为讨论入口。PR 可以作为 proposal，但被接受的改动先导回内部 source repo，经过 review / check 后，再通过公开快照发布。

反馈应尽量包含：

- 使用者身份和场景。
- 试读或试跑到的 Journey / Mission / Lesson。
- 学生年龄段和基础，不提交学生个人身份。
- 具体卡点、耗时、硬件 / 软件环境和可脱敏证据。
- 期望怎样改进：入口、说明、图示、检查表、硬件替代、术语或 Lesson 长度。

## Privacy and Safety Boundaries（隐私与安全边界）

公开反馈不得包含：

- 学生姓名、照片、视频、联系方式、学校 / 班级标识或精确位置。
- 未经同意的学生作品、聊天记录或课堂录音录像。
- Wi-Fi 密码、AP 名称、IP、MAC、设备序列号、私有仓库路径或真实内部环境信息。
- 未脱敏的报错截图、日志、文件路径或账号信息。

硬件试跑时遵守 `docs/03-Hardware-Kit.md` 和 `docs/04-ESP32-Arduino-IDE-Quickstart.md` 的边界。学生不自行选择电源，不随机改接线，不把 5V 信号直接接入 ESP32 / Pico / Raspberry Pi GPIO，不直接用 GPIO 驱动大电流负载。强光只照传感器窗口，不照人眼。

## Public Scope（公开范围）

Open Pilot 公开快照采用轻量公开范围：

- 公开课程正文、Open Pilot 材料、反馈模板、贡献规则、license 和第三方说明。
- 公开轻量 workflow：authoring guide、project workflow、public export manifest 和检查脚本。
- 公开精简 review 证据：只保留 review index，不导出 standalone review summary。
- 不公开内部 maintainer handover、owners、hooks、change template、详细 per-lesson review、batch integration 流水账或临时本地维护记录。

公开范围由 `workflow/public-export-manifest.txt` 控制。发布或同步公开快照时，必须通过 `python3 workflow/checks/docs-check.py --public`。

## Release and Sync Checks（发布与同步检查）

执行 GitHub 发布或后续同步时必须确认：

- `LICENSE` 和 `THIRD_PARTY_NOTICES.md` 已进入 public snapshot。
- `workflow/public-export-manifest.txt` 只包含公开范围内的路径。
- 导出目录不包含内部 Git 历史、内部 handover、详细 review 噪音、内部路径、账号、token、私有网络或学生 PII。
- `FEEDBACK.md` 中的隐私和未成年人信息边界保持有效。
- 发布后由 Maintainer 定期整理反馈，并按证据进入 post-pilot revision。

本文件说明 Open Pilot 公开反馈边界，不声明课程是稳定版本，也不替代 `COURSE_STATUS.md` 的当前状态判断。
