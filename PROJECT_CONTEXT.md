# Project Context（项目上下文）

## Version Positioning（版本定位）

Junior Computer Engineering 的 Architecture Baseline 用于稳定课程世界观、设计边界、文档职责和后续扩展方向。早期 v0.3 是该 baseline 的形成阶段；当前版本和完成状态以 `COURSE_STATUS.md` 为准。

后续写作者和 Agent 应扩充现有架构，而不是重新设计课程理念。所有新增内容都应服务于已经冻结的核心决策。

## Vision（愿景）

培养工程思维，而非工具使用。

学生最终应理解：计算机不是只运行程序的屏幕设备，而是一类能够感知信息、处理信息、产生输出并影响真实世界的系统。

## First Principles（第一性原理）

Real World → Information → Input → Transform → Output → Feedback → Real World。

这个模型是课程的主线。所有硬件、项目、实验和故事都应回到这条链路：真实世界产生信息，系统通过输入获得信息，经过转换形成决策或行为，再通过输出影响世界，新的结果又成为下一轮反馈。模型图中的 `Real World` 是统一 token；在具体 J5 场景中可以说环境条件，但不另立 `Environment` 作为另一套第一性模型。

## Frozen Decisions（冻结决策）

- 课程正文以 Markdown 为主
- 基本元件→微控制器→通用计算设备
- Journey按工程模型组织
- Overview回答Why
- Blueprint回答What
- Lesson回答How
- Question Driven
- Learning by Building
- Less, but Better
- Never Explain Everything

## Non Goals（非目标）

不是Arduino/Linux/竞赛教程。

课程不以掌握某个硬件平台为目标，不以覆盖 API、语法、协议细节或竞赛题型为目标。硬件只作为学生理解工程系统的载体。

## Target Learners（目标学习者）

学习者主要是 12-18 岁中学生。典型学生已经接触过 Python、C++、Scratch、JavaScript、图形化机器人编程或类似环境，并能理解变量、条件、循环、事件或函数中的一部分概念。课程不要求学生具备电子电路、Arduino、ESP32、Raspberry Pi 或其他具体硬件平台经验；这些工具会作为工程模型的载体逐步引入。若小学高年级学生基础较强，并且教师能提供更密集的脚手架和安全预检查，也可以在局部 Lesson 中适配；但这不是课程主受众。

“有编程基础”在本课程中不等于能独立写复杂程序。它只意味着学生知道程序可以表达规则，能够接受“输入改变，程序执行路径也会改变”的基本想法。

12-14 岁或硬件经验较少的学生需要更多半成品、可观察现象和教师预检查；15-18 岁或编程经验较强的学生可以承担更多证据记录、模型解释、调试推理、设计取舍和扩展挑战。课程的共同目标不是推进得更快，而是让不同基础的学生都建立可迁移的工程师思维。

## Document Responsibilities（文档职责）

`PROJECT_CONTEXT.md` 只保存不可随意改动的核心上下文，包括 Vision、First Principles、Frozen Decisions、Non Goals 和 Workflow。它不是课程介绍、阶段状态表或完整设计说明。

`docs/00-Course-Overview.md` 回答 Why：为什么要设计这门课，学生需要形成怎样的世界观，课程如何看待真实世界、信息、模型、实验、工具和长期成长。面向读者的理念解释放在 Overview，不在 Context 里重复展开。

`docs/01-Blueprint.md` 回答 What：课程由哪些 Journey 构成，每个 Journey 面向什么核心问题，Mission 如何组织，硬件如何映射，评估如何观察。结构表、Mission 架构和范围边界放在 Blueprint，不在 Context 里重复维护。

Journey 文档回答某一阶段的学习结构。Mission 文档回答一个学习单元的任务设计。Lesson 文档回答一节课如何展开。

`DOCUMENTATION_MAP.md` 只回答从哪里读起和各类文档如何定位，不替代 Context、Status、Overview 或 Blueprint。

## Workflow（工作流）

Project Context → Overview → Blueprint → Journey → Mission → Lesson

后续生成内容时，应先读取 `PROJECT_CONTEXT.md`，再读取 Overview 和 Blueprint。不得跳过上下文直接生成 Lesson。

Markdown 是课程正文的主要源格式；可运行 sketch、教师 artifact、检查脚本或导出文件可以作为辅助材料存在，但不得替代 Markdown 中的教学目标、模型解释和 review 结论。

## Expansion Rule（扩展规则）

后续扩展应先判断缺口类型：Pilot use 教师材料、已有 Lesson 修订、post-pilot 反馈修正、后续卷迁移设计或评估样例。除非发现 Frozen Decisions 自相矛盾，否则不应新增顶层理念，不应替换第一性模型，也不应把课程改写成工具教程。

2026-07-02 经 Human 确认，硬件 Frozen Decision 从按平台品牌递进改为按能力层递进。后续硬件文档和 Mission / Lesson 应逐步迁移到新的能力层路线：基本元件用于看见连接和输入输出现象；微控制器用于连接真实世界并完成输入、输出、转换和通信；通用计算设备用于组织更复杂的信息、视觉、界面、文件、服务和系统反馈。ESP32 是 Foundation 默认微控制器实现，PC 是默认通用计算设备；Raspberry Pi 不作为 Foundation 必备硬件，只作为独立设备或嵌入式 Linux 迁移扩展。
