# J3-EX-M1 Joystick Universe（摇杆宇宙）

## Mission Positioning（任务定位）

这个支线放在 `J3 Transform` 之后，让学生把摇杆输入映射成方向或坐标；它只强化“规则改变解释方式”，不扩展成游戏开发课。

## Experiment Definition（实验定义）

核心玩法：学生把摇杆方向变成两个数字，再把方向映射成 LED 或文字反馈。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Hand Motion → X/Y Reading → Direction Label
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, dual-axis joystick module, Serial Monitor, optional LED
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只读取摇杆 X/Y，并判断左、右、上、下之一。

唯一核心变量：二维输入映射。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；双轴摇杆模块 1 个；USB 数据线 1 根。VCC → 3.3V，GND → GND，X/Y → 教师固定 ADC 引脚。
```

教师预配置：教师固定 ADC 引脚并给出方向判定模板；学生只推摇杆观察变化。

学生边界：学生可以修改参数、观察反馈和记录结果；不能自行更换传感器、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若坐标解释过载，只保留左右方向。

## Student Feedback（学生反馈）

学生应获得即时反馈：方向标签是否随摇杆移动变化，文字或 LED 反馈是否与方向映射表一致。反馈必须来自 X/Y 读数、方向标签和输出观察。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 如需升级到 PC、网页、Raspberry Pi 或无线通信，必须另行通过 gate。
