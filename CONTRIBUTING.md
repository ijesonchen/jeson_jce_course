# Contributing（贡献说明）

当前项目准备进入 Open Pilot / Public Feedback Release。欢迎外部读者提供反馈、提出小范围修正和帮助复现问题，但本阶段不以扩大课程范围为目标。

Open Pilot 使用 GitHub Issues 收集反馈，PR 可以作为 proposal。GitHub public repo 是公开快照和反馈界面，不是唯一事实源；被接受的 PR 先导回内部 source repo，经过 review / check 后，再通过下一次公开快照发布。

当前不要求 CLA / DCO。提交 issue 或 PR proposal 即表示你同意：文档、课程正文和说明性材料按 `CC BY-SA 4.0` 授权；代码、sketch、脚本和可执行示例按 `MIT` 授权。

## What to Read First（先读什么）

提交 issue 或 PR 前，建议先读：

- `README.md`
- `DOCUMENTATION_MAP.md`
- `COURSE_STATUS.md`
- `PROJECT_CONTEXT.md`
- `docs/00-Course-Overview.md`
- `docs/01-Blueprint.md`
- `docs/03-Hardware-Kit.md`
- `docs/04-ESP32-Arduino-IDE-Quickstart.md`
- `FEEDBACK.md`

如果你要修改课程正文、workflow 或 review 记录，还需要读：

- `AGENTS.md`
- `workflow/PROJECT_WORKFLOW.md`
- `workflow/Authoring-Guide.md`

## What You Can Contribute（可以贡献什么）

| 类型 | 说明 |
| --- | --- |
| 反馈 issue | 按 `FEEDBACK.md` 提交阅读、备课、试跑或硬件复现反馈 |
| 小修建议 / PR proposal | 错字、链接、术语一致性、表格修正、明显遗漏说明；被接受后导回内部 source repo，再由公开快照发布 |
| 复现记录 | 脱敏后的环境、硬件、日志、课堂组织和卡点证据 |
| 教师视角建议 | 备课顺序、检查表、fallback、学生卡点和时间估计 |
| 硬件兼容反馈 | 板型、传感器、接线、电平、供电和安全边界问题 |

PR proposal 应尽量小，一次只处理一个问题或一个紧密相关的文件组。Maintainer 可以先把 PR proposal 转成 issue 或 review item；接受后会保留作者信息或在同步说明中引用原 PR。

## What Is Out of Scope Now（当前不接受什么）

未经 Maintainer 和 Human gate，不要提交以下改动：

- 新增未授权 Lesson，尤其是 J1 / J2 exploration Lesson。
- 修改课程定位 `Build Engineers, Not Tool Users.`。
- 替换第一性模型 `Real World → Information → Input → Transform → Output → Feedback → Real World`。
- 修改硬件路线 `基本元件 → 微控制器 → 通用计算设备`。
- 把课程改成 Arduino、Linux、API、竞赛或硬件套件教程。
- 让 Raspberry Pi、MicroPython、摄像头、复杂本地服务或新板卡进入 Foundation 默认主线。
- 引入外部供电、大电流负载、无线 / Web / 本地服务、摄像头或非默认工具链，而没有先讨论硬件与安全影响。
- 提交学生个人信息、课堂照片视频、真实网络信息、账号、token、密钥或内部路径。

## PR Proposal Guidance（PR 提案说明建议）

如果提交 PR proposal，请说明：

```markdown
## 用途（Purpose）

- 这次改动解决什么问题：

## 范围（Scope）

- 修改文件：
- 涉及 Journey / Mission / Lesson：
- 是否影响课程阶段或完成态：是 / 否

## 学习与课堂影响（Learning and Classroom Impact）

- 适用年龄段：12-14 / 15-18 / 成人 review / 未涉及
- 是否改变学生操作：
- 是否改变教师准备：

## 硬件与安全影响（Hardware and Safety Impact）

- 是否新增或改变硬件：是 / 否
- 是否涉及供电、电平、大电流、无线、本地服务或摄像头：是 / 否
- 安全边界说明：

## 隐私影响（Privacy Impact）

- 是否包含真实课堂数据：是 / 否
- 是否已脱敏：是 / 否

## 检查（Checks）

- 是否运行 `python3 workflow/checks/docs-check.py --public`：
- 其他检查：
```

## PR Import Flow（PR 导入流程）

Maintainer 处理 GitHub PR 时，默认流程是：

```text
GitHub PR
  -> 下载 patch
  -> 导入内部 source repo 的 feature branch
  -> review / revise / docs-check
  -> 合入内部 source repo
  -> 重新 export public snapshot
  -> push 到 GitHub public repo
```

Maintainer 在内部 source repo 中有导入和复审工具；public snapshot 不公开这些内部操作脚本。这个流程的目的不是拒绝外部贡献，而是避免 public repo 和内部 source repo 各自独立演化，导致课程正文和状态记录分叉。

## Documentation Style（文档风格）

- 状态文档、workflow 文档、review summary、gate package 默认中文为主。
- 保持简洁，避免重复同一结论。
- 不把 roadmap 写成当前待办列表。
- 不在 Lesson 中堆知识点；优先服务模型、证据、调试和工程思维。
- 新术语应和 `PROJECT_CONTEXT.md`、Overview、Blueprint 保持一致。

## License and Contribution Terms（许可证与贡献条款）

本项目采用拆分许可证：

- 课程文档、Journey、Mission、Lesson、review summary 和说明性材料：`CC BY-SA 4.0`。
- 代码、sketch、脚本和可执行示例：`MIT`。

第三方工具、库、硬件平台和 API 保留其自身许可证。新增依赖时，请同步更新 `THIRD_PARTY_NOTICES.md`。
