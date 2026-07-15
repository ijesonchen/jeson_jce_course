# J5-EX-M1 Magnetic Door Guard（磁力门卫）

## Mission Positioning（任务定位）

这个支线放在 `J5 System` 之后，让学生把门磁输入、规则和提醒输出组合成小系统；它强化系统链路，不扩展成安防产品。

## Experiment Definition（实验定义）

核心玩法：学生做一个“门开了”提醒器，观察磁铁接近和离开时系统状态如何变化。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Door State → Magnetic Input → Alert
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, reed switch or Hall sensor module, magnet, LED or buzzer
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只判断磁铁靠近 / 离开，并用 LED 或蜂鸣器提示。

唯一核心变量：二态输入。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；干簧管或霍尔模块 1 个；磁铁 1 个；LED 或蜂鸣器 1 个；USB 数据线 1 根。
```

教师预配置：教师固定传感器供电和信号引脚，验证磁铁距离。

学生边界：学生可以修改参数、观察反馈和记录结果；不能自行更换传感器、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若误触发多，只把它作为开/关状态观察，不组合报警规则。

## Student Feedback（学生反馈）

学生应获得即时反馈：磁铁靠近 / 离开是否改变门状态，提醒反馈是否只在约定状态触发。反馈必须来自状态记录和 LED / 蜂鸣器观察。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 如需升级到 PC、网页、Raspberry Pi 或无线通信，必须另行通过 gate。
