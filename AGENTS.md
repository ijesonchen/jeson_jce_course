# AGENTS（智能体说明）

这是 `Junior Computer Engineering` 公开快照使用的轻量 Agent 指南。

## Read These Files First（先读这些文件）

编辑或复审公开材料前，先阅读：

1. `README.md`
2. `DOCUMENTATION_MAP.md`
3. `PROJECT_CONTEXT.md`
4. `COURSE_STATUS.md`
5. `OPEN_PILOT.md`
6. `CONTRIBUTING.md`
7. `workflow/README.md`
8. `workflow/Authoring-Guide.md`

如果任务涉及硬件，还要阅读：

- `docs/03-Hardware-Kit.md`
- `docs/04-ESP32-Arduino-IDE-Quickstart.md`

## Public Contribution Boundaries（公开贡献边界）

GitHub 公开仓库是反馈和公开快照界面。内部 source repo 仍是事实源。

公开 PR 是 proposal。采纳的改动会导回内部 source repo，经过 review / check 后，再通过后续公开快照发布。

未经 Maintainer / Human 明确批准，不要修改：

- 课程定位：`Build Engineers, Not Tool Users.`
- 核心模型：`Real World -> Information -> Input -> Transform -> Output -> Feedback -> Real World`。
- 硬件学习路径：`基本元件 -> 微控制器 -> 通用计算设备`。
- release identity、license、贡献条款、公开范围或隐私规则。
- Foundation 默认硬件或工具链。
- 未授权的 J1 / J2 exploration Lessons。

## Checks（检查）

公开快照检查：

```bash
python3 workflow/checks/docs-check.py --public
```

GitHub 发布执行由内部 source repo 维护；公开快照不包含详细发布操作。
