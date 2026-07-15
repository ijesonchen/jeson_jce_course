# J2-EX-M2 Distance Radar（距离雷达）

## Mission Positioning（任务定位）

这个支线放在 `J2 Input` 之后，让学生用距离读数作为猜测物体位置的线索；它只强化输入证据，不把课程提前变成机器人项目或 Transform 规则课。

## Experiment Definition（实验定义）

核心玩法：学生移动手、书本或纸板，让同伴只看 Serial Monitor 的距离读数来猜物体在近处、中间还是远处。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Object Distance → Distance Reading → Position Clue
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, HC-SR04 with teacher-prebuilt Echo level handling, Serial Monitor
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只记录近 / 中 / 远三个教师标记位置的距离读数，并让同伴根据读数猜位置。

唯一核心变量：距离读数是否足以作为位置线索。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；HC-SR04 1 个；USB 数据线 1 根。VCC → 教师预制 / 确认的 5V，GND → ESP32 GND，Trig → GPIO 5，Echo → 教师预制分压/转换 → GPIO 19。
```

教师预配置：教师预制或确认测距模块供电，预制 Echo 电平处理并验证三个标记位置能产生可比较读数；学生只移动物体和记录读数。

学生边界：学生可以修改参数、观察反馈和记录结果；不能自行更换传感器、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若时间不足，不做盲猜，只保留三个位置的串口读数记录。本 Mission 默认不加蜂鸣器；如教师要演示声音反馈，必须作为 teacher-only demo 另行准备，不进入学生默认试用。

## Student Feedback（学生反馈）

学生应获得即时反馈：同伴只看距离读数时，是否能猜出物体所在位置。反馈必须来自距离读数、实际位置和同伴猜测记录。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 如需升级到 PC、网页、Raspberry Pi 或无线通信，必须另行通过 gate。
