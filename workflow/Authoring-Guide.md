# Authoring Guide（写作指南）

## Purpose（用途）

本文件回答一个问题：如何把已经冻结的 Architecture Baseline 写成可教、可 review、可迭代的 Journey、Mission 和 Lesson。它不新增课程理念，只约束后续写作和扩展方式。

## Base Language（基础语言）

整个项目以中文为基础语言。面向课程作者、教师、家长和学生的正文说明都应优先使用自然中文表达；标题层使用英文在前、中文在后的双语格式，便于学生优先注意英文表达，同时保留中文解释。

英文只在两类场景中使用：

- 工程领域中难以避免的标准术语
- 需要和代码、硬件文档或国际资料保持一致的词条

## Term Rules（术语规则）

关键术语第一次出现时，应给出中英对应关系：

- Real World（真实世界）
- Information（信息）
- Input（输入）
- Transform（转换）
- Output（输出）
- Feedback（反馈）
- Model（模型）
- Abstraction（抽象）
- Journey（学习旅程）
- Mission（任务单元）
- Lesson（课时）

后续可以根据上下文使用中文或英文，但不能无规则混用。面向学生的材料优先使用中文；常用工程词条可以保留英文 token。顶层模型图统一使用 `Real World → Information → Input → Transform → Output → Feedback → Real World`。如果正文需要说“环境”，应明确它是 Real World 中的具体环境条件，不替代 `Real World`。

## Heading Language（标题语言）

所有 Markdown heading / title 默认采用英文在前、中文在后的中英双语格式：

```text
English Title（中文解释）
编号 English Title（中文解释）
```

Journey、Mission、Lesson 的主标题应先使用英文说明学习对象或任务目标，再在括号中保留中文解释。重复出现的结构标题必须保持中英文映射一致，例如所有 Lesson 文件都使用 `Lesson Brief（课时简报）`，所有 Mission 文件都使用 `Mission Identity（任务身份）`。

常用技术词条和课堂交流中更常用的英文缩写可以保留英文，例如 `LED`、`L1`、`PC`、`IDE`、`Arduino IDE`、`Serial Monitor`。第一次出现时给出中文解释即可，后续不要反复展开成中文全称；在标题中可以写成 `ESP32 Microcontroller Pack（ESP32 微控制器包）` 这类英文标题加中文解释的形式。

不要写中英词块交错且缺少解释的标题，例如 `Task 1: 观察基准消息`。学生课堂操作提示也应使用英文标签在前、中文解释在后，例如 `Task 1（任务一：观察基准消息）`。

历史 review 证据的正文含义应保持不变；如果整理 Markdown heading，也应遵循本规则补齐双语标题。新增公开课程文档不应继续新增无解释的陌生英文标题。

## Learner Profile（学习者画像）

默认学习者为 12-18 岁中学生，具备以下特点：

- 接触过 Scratch、Python、C++、JavaScript、图形化机器人编程或类似环境
- 大致理解变量、条件、循环、事件中的一部分概念
- 不假设具备电子电路、嵌入式开发、Linux 或通信协议经验
- 不假设具备系统化调试能力

“有编程基础”不等于能独立写复杂程序，只意味着学生理解程序能表达规则。

12-14 岁或硬件经验较少的学生，需要更多教师预配置、半成品、具体现象和短任务；15-18 岁或编程经验较强的学生，可以增加证据记录、模型解释、调试推理、设计取舍和扩展挑战。不要把年龄当成唯一分层标准，优先根据学生已有经验和课堂证据调整脚手架。

## Default Duration（默认时长）

标准 Lesson 默认按 90 分钟设计。

| 时长 | 适合场景 | 风险 |
| --- | --- | --- |
| 60 分钟 | 轻量探索、复习、单一现象观察 | 可能来不及建模和总结 |
| 90 分钟 | 标准 Lesson、完整小闭环 | 需要控制变量，避免内容过满 |
| 120 分钟 | 系统集成、调试、Final Project | 容易疲劳，需要中途节奏切换 |

## Course Granularity（课程粒度）

### Volume → Journey → Mission → Lesson（卷 → 学习旅程 → 任务单元 → 课时）

- Volume：长期路线中的一卷
- Journey：围绕核心工程问题展开的一段学习旅程
- Mission：由 2–4 个 Lesson 承载的任务单元
- Lesson：一节具体展开的教学活动

如果需要记录 Topic，优先作为 Mission 内部标签，而不是新增正式文档层级。

## Mission Structure（任务单元结构）

Mission 是 Journey 和 Lesson 之间的实验规格层。它应围绕一个清晰的工程问题定义完整实验、硬件契约、学习边界和 Lesson 拆解，不应只是器材清单、知识点目录或解释性 brief。

Mission 的主结构建议先回答老师和后续 Author 最需要的问题：本 Mission 是什么、做什么实验、用哪些硬件、学生应看懂什么、后续 Lesson 怎样拆。`Question → Predict → Observe → Experiment → Model → Challenge → Summary` 仍然保留，但应作为学习流程骨架，而不是全文主结构。

推荐结构：

```text
Mission Identity
Mission Role in Journey
Experiment Definition
HW Kit / Hardware Contract
System Model
Learning Boundaries
Observable Evidence
Expected Outcomes
Assessment Signals
Lesson Decomposition
Learning Flow Skeleton
Extensions and Non-goals
```

Mission 中可以包含多个 Topic，但这些 Topic 必须服务于同一个核心问题。

### Mission Identity（任务身份）

Mission Identity 说明本 Mission 属于哪个 Journey，回答哪个核心工程问题，以及它在课程中的最小角色。它应避免重新讲一遍 Journey 的整体理念。

### Mission Role in Journey（任务在 Journey 中的作用）

Mission Role in Journey 说明本 Mission 承接前一个 Mission 的什么关系，又为后续 Mission 或 Lesson 铺什么路。它可以说明本 Mission 相比相邻 Mission 新增的唯一主要工程关系。

### Experiment Definition（实验定义）

Experiment Definition 定义完整实验，而不是展开课堂步骤。它至少说明：

- 最小成功标准：出现什么现象，就说明实验成立。
- 默认课堂实现路径：教师采用哪一种最小实现，不并列展开多种技术方案。
- 唯一核心变量：本 Mission 最希望学生观察哪个变化。
- 核心现象：学生能直接看到、听到、读到或记录到什么。
- 最终系统关系：学生应能用图、表或语言表达什么关系。

### HW Kit / Hardware Contract（硬件套件 / 硬件契约）

HW Kit / Hardware Contract 把 `docs/03-Hardware-Kit.md` 中的采购分组转成本 Mission 的硬件契约。它至少说明：

- 引用 `docs/03-Hardware-Kit.md` 中的哪些分组和器材。
- 每组使用数量和教师备用数量。
- 每个器材在本 Mission 中承担的角色。
- 哪些内容由教师预配置或预检查。
- 学生是否需要独立搭建、上传、配网或只观察。
- 当前硬件为什么已经足够暴露本 Mission 的工程关系。
- 本 Mission 明确不引入哪些更复杂硬件或环境。

Mission 不写完整接线步骤、引脚表和学生逐步操作。那些内容留给 Lesson。

### Lesson Decomposition（课时拆解）

Lesson Decomposition 定义后续 2–4 节 Lesson 的拆分边界。每个 Lesson 至少说明唯一核心变量、主要模型产物和不应跨越的边界。

如果无法把 Mission 拆成清楚的 Lesson，通常说明 Mission 的实验定义仍然不够稳定，或一次引入了太多新变量。

### Learning Flow Skeleton（学习流程骨架）

Learning Flow Skeleton 承接原有学习流程：

```text
Question → Predict → Observe → Experiment → Model → Challenge → Summary
```

它用于帮助后续 Lesson 保持学习节奏，但不替代 Mission 的实验定义、硬件契约和 Lesson 拆解。

## Lesson Structure（课时结构）

单节 Lesson 默认包含以下环节：

| 环节 | 目的 |
| --- | --- |
| 现象引入 | 让学生先看见真实现象 |
| 问题与预测 | 让学生在动手前表达预期 |
| 搭建与实验 | 完成最小系统，只改变一个核心变量 |
| 观察与调试 | 处理真实故障与异常 |
| 建模与表达 | 形成系统图、状态图或输入输出表 |
| 小挑战 | 让模型迁移到相邻情境 |
| 总结 | 用自己的话说清本节模型 |

## Core Writing Principles（核心写作原则）

### One Main New Variable Per Lesson（每节课一个主要新变量）

新元件、新规则、新通信方式、新调试模式不应同时大量出现。否则学生很难判断自己到底学会了什么。

### Model Before Knowledge Points（先建模，再讲知识点）

每个 Lesson 都应留下模型产物，例如：

- `Input → Transform → Output` 图
- 输入输出表
- 状态图
- 消息格式表
- 故障定位图

没有模型产物的课程，很容易退化成照步骤搭作品。

### Tools Are Carriers（工具是载体）

如果一节课的核心问题只能表述为“学习某个 API”或“使用某个模块”，说明它偏离了课程方向。

### Never Explain Everything（不一次解释完）

第一次遇到某个概念时，只解释到足以支持当前模型。不要过早展开完整电学理论、网络协议、Linux 原理或 AI 理论。

### Micro Knowledge（微知识）

微知识（Micro Knowledge）是 Lesson 中短小的背景知识说明，用来帮助学生理解当前系统，而不是补完整学科知识。

每个 Lesson 默认最多放 1–2 个微知识。每个微知识应满足：

- 只解释当前实验或模型正在使用的概念
- 3–6 句话，或一张简图 / 小表 / 类比
- 明确说明它在当前系统中起什么作用
- 不引入当前项目不需要的公式、分类或历史背景
- 不作为背诵考点

微知识不能挤占核心实验和模型产物。如果 90 分钟内时间不足，应删减微知识，而不是删掉预测、实验、建模或总结。

适合写成微知识的内容包括：

- 简单电路：电源、路径、方向、电阻、LED、开关、接地
- 图示语言：接线图、电路图、系统图、状态图、消息图
- 常见元件：按钮、蜂鸣器、舵机、电位器、常见传感器
- 控制器：微控制器、ESP32、GPIO、引脚
- 程序与状态：变量、计时、状态、内存
- 通信与网络：消息、格式、发送、接收、地址、连接
- 操作系统：文件、进程、设备、服务

不适合写成微知识的内容包括：

- 完整欧姆定律推导
- 完整 ESP32 / Arduino API 清单
- 传感器内部物理机制的系统讲解
- TCP/IP 分层模型
- Linux 命令大全
- 机器学习训练流程

微知识应使用学生能理解的表达。例如，电阻可以先解释成保护 LED 的“保护栏”，内存可以解释成程序运行时的“临时笔记本”，网络消息可以解释成设备之间约定格式的小纸条。

#### Diagram Writing Rules（图示写作规则）

接线图说明“真实器材怎么连”，电路图说明“连接关系如何工作”，系统图说明“信息和控制如何流动”。不要在同一张图里同时承担所有功能。

硬件 Lesson 中的接线图、电路图必须与本节最小硬件集合一致。图中不应出现本节没有使用的器材、引脚或供电方式。

J1 早期允许使用简化电路图，例如：

```text
ESP32 GPIO → Resistor → LED → GND
```

这类图不是为了训练专业电路图阅读，而是为了让学生把真实接线和输出模型对应起来。

简单连接关系优先使用 text 或 Mermaid。只有当图片能提供明显增益时，才生成 PNG 等图片资产，例如：

- 真实面包板孔位图
- 多元件复杂接线图
- 学生需要照图独立搭建的电路图
- Mermaid / text 难以表达的空间关系

如果确实需要生成 PNG，Author 可以用 Python 绘图库生成可复用图片资产；生成后必须实际查看图片效果，再决定是否保留。不要为了替换一张简单 Mermaid 图而生成低增益图片。

如果 Lesson 使用微知识，Lesson brief 应说明：

- 本节课有哪些微知识
- 每个微知识服务哪个模型关系
- 哪些相关知识本节不展开
- 是否需要配图，以及图是接线图、电路图、系统图还是消息图

微知识推荐格式：

```text
### 微知识：[概念名]（Micro Knowledge）

它在本节课中的作用：[一句话说明]

[3–6 句话解释，使用类比或当前实验现象。]

本节不展开：[列出 1–3 个暂不讲的相关知识]
```

## Assessment Evidence（评估证据）

评估不以背知识点为主，而以模型是否建立为主。


| 能力 | 可观察表现 | 证据 |
| --- | --- | --- |
| Explain | 能解释系统如何工作 | 口头说明、系统图 |
| Predict | 能在实验前预测变化 | 预测记录、输入输出表 |
| Model | 能表达系统关系 | ITO 图、状态图 |
| Debug | 能沿模型分段定位问题 | 检查记录、故障图 |
| Transfer | 能把模型迁移到新场景 | 改造任务、挑战题 |
| Reflect | 能说明设计取舍 | 简短文字说明 |

## Hardware and Environment Constraints（硬件与环境约束）

- 基本元件、微控制器和通用计算设备都是载体，不是主角
- Foundation 默认微控制器实现为 ESP32；Arduino 和 Raspberry Pi Pico 可作为备用、迁移或教师已有库存路径
- Foundation 默认通用计算设备为课堂 PC；Raspberry Pi 只作为独立设备或嵌入式 Linux 迁移扩展
- 课堂 PC 有两种身份：J1–J4 默认只是开发与观察工具，J5 需要系统集成时才作为学生需要理解的通用计算设备
- Foundation 默认开发路径为 ESP32 + Arduino IDE；MicroPython 可作为后续运行时迁移扩展，不和 Arduino IDE 在同一 Mission 中并列维护两套学生路径
- 早期优先使用更简单的器材暴露更清晰的关系
- 如果更复杂的硬件没有引入新的工程关系，应退回更简单的工具
- 外部图片和接线图进入课程前必须检查是否与当前粒度匹配
- 硬件实验应优先引用 `docs/03-Hardware-Kit.md` 的推荐器材和固定配置

### Hardware Progression Writing Requirements（硬件递进写作要求）

Journey、Mission 和 Lesson 作者必须先写清当前硬件选择，而不是边写边增加器材。

每个 Journey 文档至少说明：

- 本 Journey 允许使用的能力层
- 本 Journey 暂缓使用的能力层或具体设备
- 当前验证入口使用哪些最小硬件
- 这些硬件如何服务本 Journey 的核心工程问题
- 哪些硬件只作为后续扩展示例，不进入当前样例链路

每个 Mission 至少说明：

- 当前使用的最小硬件集合
- 这些硬件服务哪个工程关系
- 是否引入新的硬件层级
- 如果引入新硬件层级，它解决了什么旧硬件无法自然呈现的问题
- 引用 `docs/03-Hardware-Kit.md` 中的哪些采购分组和器材
- 每组实际使用数量和教师备用数量
- 哪些内容由教师预配置或预检查
- 供电与连接假设
- 学生是否需要独立搭建、上传、配网或只观察
- 本次明确不引入哪些更复杂硬件

每个 Lesson brief 至少说明：

- 本节课唯一的主要新变量
- 本节课是否新增硬件
- 新硬件是否会和新概念、新语法、新调试方式叠加
- 本节课引用 `docs/03-Hardware-Kit.md` 中的哪些器材
- 供电与连接假设
- 是否需要教师预搭建或预检查
- 如果硬件负担过重，哪些器材可以后移到下一节
- 输出、输入或通信失败时，学生能否观察到故障并沿模型定位

新硬件层级、新编程环境和新主要概念不宜在同一节课中首次出现。例如，第一次使用 ESP32 开发环境、第一次搭建面包板电路、第一次写程序控制输出，若全部叠在同一节课中，通常会超过入门学习者的负担。J1 首个 90 分钟 Lesson 不应同时承担首次开发环境配置、首次 ESP32 上传、首次面包板独立接线、首次代码控制输出和首次硬件故障排查；无法避免时，Lesson 应拆分，或由教师预先配置环境、预烧录程序、预检查基础连接。

### Minimum Viable Complexity（最小可行复杂度）

硬件选择遵循最低可用复杂度。只要 Breadboard、LED、电阻、开关等基本元器件足以暴露连接、路径、方向或输出关系，就不要提前引入更复杂器件。

ESP32 在 J1–J3 应先作为普通微控制器使用，只使用 GPIO、输入输出和串口观察。ESP32 的无线能力应服务“系统之间交换信息”，通常到 J4 再进入。课堂 PC 作为开发与观察工具可以早期存在；课堂 PC 作为通用计算设备进入学生模型时，应服务视觉、界面、文件、本地服务或更复杂的信息处理，通常放在 J5。Raspberry Pi 的进入应服务“从 PC 迁移到独立小型计算设备”，不作为 Foundation 默认路径。

MicroPython 的进入条件不是“代码更短”或“互动更快”，而是课程目标明确变成“同一微控制器能力层可以迁移到另一种运行时”。如果引入 MicroPython，必须单独设计运行时迁移 Mission，不在同一节课同时解释 Arduino sketch、MicroPython REPL、固件、板上文件和硬件接线。

不要因为一个 Journey 往后推进，就自动升级硬件。Journey 的递进是工程模型递进，硬件的递进只在新的工程关系需要它时发生。

### Hardware Overload Signals（硬件过载信号）

出现以下情况时，Author 应主动降级硬件或拆分 Lesson：

- 一节课首次出现两个以上新器件
- 学生需要同时理解新接线、新代码、新概念和新调试方法
- 项目看起来更丰富，但模型产物没有变清楚
- 故障表现太多，学生无法判断问题在哪一段
- 复杂硬件只是让作品更炫，而没有引入新的工程关系

### Student-facing Terms（面向学生的术语）

面向学生正文时，Input、Transform、Output、Communication、System 等英文术语只在第一次括注出现。课堂主表达优先使用“系统读到了什么”“程序怎样决定”“输出改变了什么”“消息发给了谁”这类中文问题。

### Hardware Experiment Reproducibility（硬件实验可复现性）

硬件 Lesson 不是只写教学流程，还必须让不熟悉本实验的教师能够复现。`docs/03-Hardware-Kit.md` 只维护可复用的硬件清单、规格和安全边界；本节固定实验配置必须写在 Lesson 文档中。

每个硬件 Lesson 应写成一套共同实验，而不是“教师做一套、学生做一套”。教师和学生参与同一个实验系统；区别只在于哪些部分由教师课前预配置、哪些部分由学生观察、修改、搭建或调试。

每个硬件 Lesson 必须包含一段压缩后的 `实验配置与预配置`：

- 固定实验配置
- 器材名称和常见规格
- 每组数量和教师备用数量
- 供电方式
- 接线图或简化电路图
- 教师预搭建或预检查内容
- 学生参与边界：观察、修改参数、独立搭建、教师检查后继续
- 安全注意事项
- 故障排查表
- 学生记录表或预测表

不再把同一个实验拆成“固定实验配置”“教师演示与备用清单”“你手边应有”三份重复清单。推荐合并为：

```text
实验配置与预配置
课堂实验流程
检查与调试
记录与模型
```

实验配置中可以有 `教师课前预配置` 和 `学生参与` 两列，但不要让读者误以为这是两套不同实验。学生正文只保留完成实验所需的最少图示、表格和步骤；若器材表已经在实验配置中出现，学生区不要再完整重复一遍。

不要只写“准备电源、电阻、微控制器”。应写成可执行的配置，例如：

```text
ESP32 DevKit
USB 供电
GPIO 23 → 220Ω/330Ω 电阻 → LED 正极
LED 负极 → GND
```

如果 Lesson 需要学生搭建电路，必须明确每一步的参与边界：教师课前预配置、课堂共同观察、学生独立搭建、教师检查后继续。边界应服务安全和节奏，不应制造两套实验。

如果 Lesson 使用 `docs/03-Hardware-Kit.md` 中没有列出的器材，Author 应先判断能否调整实验设计回到已有 Kit。确实需要新增时，说明为什么需要新增，并在 Hardware Review 后更新硬件清单。

## Student-facing Wording（面向学生的表达）

作者文档可以使用架构术语，但面向学生的内容应尽量落到具体问题：

- 发生了什么
- 系统读到了什么
- 程序怎样决定
- 输出改变了什么

不要为了让学生记住 `Input`、`Transform`、`Output` 这些词而牺牲理解体验。

## Topics Not To Explain Too Early（不应过早解释的内容）

Foundation 阶段暂不追求：

- 完整电子学理论
- 完整 ESP32 / Arduino API
- 完整通信协议栈
- Linux 系统课程
- 机器学习训练流程

这些内容不是不重要，而是不应抢占启蒙阶段的主线。
