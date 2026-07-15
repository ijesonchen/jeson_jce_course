# Course Status（课程状态）

## Status Snapshot（状态快照）

| 字段 | 当前值 |
| --- | --- |
| 公开版本 | `v0.5-open-pilot` |
| 当前阶段 | Ready for pilot / Open Pilot 公开反馈 |
| 发布方式 | GitHub public repo，使用 clean snapshot，不同步内部 Git 历史 |
| 发布状态 | 已通过 GitHub clean snapshot 公开；后续同步继续使用 public snapshot 流程 |
| 许可证 | 课程文档 / 教学内容 `CC BY-SA 4.0`；代码 / sketch / scripts `MIT` |
| 反馈方式 | GitHub Issues 为默认入口；PR 可以作为 proposal |
| 试用材料 | `PILOT_USE_GUIDE.md`、`docs/05-Teacher-Trial-Guide.md`、`trial-packages/v0.5-open-pilot/README.md` |
| 当前不是 | 正式稳定版、完整教师包、线下推广材料、独立商业课程包 |

## Completed Scope（已完成范围）

- J1-J5 主线 Lesson 已补齐。
- J1-J5 exploration Mission 已完成，可作为支线试读 / 试跑入口。
- 默认硬件与工具链为 ESP32 + Arduino IDE。
- Raspberry Pi、MicroPython、摄像头和复杂本地服务不进入 Foundation 默认主线。

## Open Pilot Goal（Open Pilot 目标）

Open Pilot 不是推广，也不是继续扩写课程正文。它的目标是公开课程材料，收集真实阅读、备课、试跑和复现反馈，用于后续 post-pilot revision。

重点验证：

- 外部读者能否理解课程目标、结构和入口。
- 教师能否判断备课路径、硬件准备和课堂风险。
- 硬件清单、Quickstart、teacher artifacts 和 Lesson 边界是否清楚。
- 学生试跑时是否出现概念、接线、上传、日志观察、时间或安全卡点。
- 哪些材料需要在 post-pilot revision 中优先修订。

## Pilot Use Materials（Pilot use 材料）

- `PILOT_USE_GUIDE.md`：说明如何选择试用范围、收集证据和提交反馈。
- `docs/05-Teacher-Trial-Guide.md`：给教师 / 助教的课前检查、课堂节奏和复盘模板。
- `trial-packages/v0.5-open-pilot/README.md`：最小试用包 manifest，按试用方案引用课程材料，不复制 Lesson 正文。

这些材料支持小范围试读、备课走查和试跑；它们不等于完整教师包，也不表示真实 Pilot use 已经发生。

## Deferred Items（延后事项）

- 课程正文完成态已锁定。
- 不补完整 teacher artifact inventory；它已明确延期，不阻塞 `ready for pilot`。
- 后续范围变化仍需 Human 另行授权。
- 不改变 Frozen Decisions、硬件路线或默认工具链。

## Release and Sync Checks（发布与同步检查）

首次 GitHub clean snapshot 已发布。后续同步或 tag 前，Maintainer 需要确认：

- `LICENSE` 和 `THIRD_PARTY_NOTICES.md` 已进入 public snapshot。
- `workflow/public-export-manifest.txt` 只包含公开范围。
- public snapshot 通过 `python3 workflow/checks/docs-check.py --public`。
- public snapshot 不包含内部 Git 历史、内部 handover、详细 review 噪音、内部路径、账号、token、私有网络或学生 PII。
- 目标 GitHub repo URL / owner、Issues / Discussions 设置和数据保留方式已确认。

## Follow-up Work（后续工作）

1. 使用 GitHub Issues 收集公开反馈。
2. 将可接受的 PR proposal 导回内部 source repo。
3. 通过后续 public snapshot 发布采纳的改动。
4. 根据反馈进入 post-pilot revision。
