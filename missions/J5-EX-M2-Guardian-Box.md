# J5-EX-M2 Guardian Box（守护盒）

## Mission Positioning（任务定位）

这个支线放在 `J5 System` 之后，让学生把一个事件输入、一个规则和一个反馈输出组织成守护盒；它强化系统链路，不追求复杂外壳、机关或联网功能。

## Experiment Definition（实验定义）

核心玩法：学生让一个倾斜事件触发守护状态变化，并用 LED 给出可见反馈。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Tilt Event Input → Guard Rule → LED Feedback
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, tilt sensor module, LED, optional checked active buzzer
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只使用一个倾斜传感器触发守护状态 / 报警反馈。

唯一核心变量：事件触发。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；倾斜传感器 1 个；LED 1 个；USB 数据线 1 根；Serial Monitor。
```

教师预配置：教师固定倾斜传感器模块、GPIO、有效电平和触发姿态。首节默认使用 GPIO 27 读取倾斜事件，GPIO 23 驱动外接 LED；LED 必须串联 220Ω / 330Ω 电阻。

普通固定材料：纸板底座、胶带或夹子可用于固定“安静姿态”和“倾斜触发”两个演示位置；它们不是新增电子器材，不改变 Hardware Kit。

学生边界：学生可以改变传感器姿态、观察反馈和记录结果；不能自行更换传感器、GPIO、供电方式、输出设备或未验证接线。若需要处理接线，由教师断开 USB 后按固定图检查并重新确认。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若时间不足，只做一个倾斜输入、一个触发规则和一个 LED 反馈；震动输入、磁力输入和蜂鸣器全部后移。

## Student Feedback（学生反馈）

学生应获得即时反馈：倾斜事件是否触发守护盒状态变化，LED 反馈是否符合事件规则。反馈必须来自事件记录、规则表、Serial Monitor 和 LED 行为。

有源蜂鸣器只作为教师检查过的可选短响反馈：必须确认 3.3V 兼容、低电流、低音量、短响，不让学生自行接线，不做持续报警。

## Future Extensions（未来扩展）

震动输入、磁力输入、第二个事件输入和声音反馈可以作为后续扩展或教师演示，但不进入首节默认路径。扩展时仍应保持一次只加入一个新变量，并重新做硬件复审。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 不做盒体机械结构、外壳机关、舵机锁扣、真实防盗系统、持续大音量报警或外部供电。
- 如需升级到 PC、网页状态页、Raspberry Pi 或无线通信，必须另行通过 gate。
