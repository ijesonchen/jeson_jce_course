# J1-EX-M1 Secret Signal Light（暗号灯）

## Mission Positioning（任务定位）

这个支线放在 `J1 Output` 之后，让学生把 LED 节奏设计成同伴能读懂的暗号；它只强化输出模式，不替代主线 Mission。

## Experiment Definition（实验定义）

核心玩法：学生设计一套闪烁暗号，让同伴根据亮灭节奏解码。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Output Pattern → Visible Signal → Peer Interpretation
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, LED, 220Ω/330Ω resistor, Breadboard, USB data cable
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只让 LED 按一种暗号节奏闪烁，并让同伴猜出含义。

唯一核心变量：输出节奏。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；LED 1 个；220Ω/330Ω 电阻 1 个；跳线 3–5 根；USB 数据线 1 根。GPIO 23 → 电阻 → LED 正极，LED 负极 → GND。
```

教师预配置：教师预先验证 GPIO 23 示例程序；学生只改 on/off 时间。

学生边界：学生可以修改参数、观察反馈和记录结果；不能自行更换传感器、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若时间不足，只完成一组短暗号，不增加第二个 LED。

## Student Feedback（学生反馈）

学生应获得即时反馈：LED 节奏是否按码本出现，同伴是否能读懂暗号，修改时间参数后暗号是否仍可识别。反馈必须来自同伴解码和实际闪烁观察。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 如需升级到 PC、网页、Raspberry Pi 或无线通信，必须另行通过 gate。
