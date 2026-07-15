# J2-EX-M1 Light Detective（光线侦探）

## Mission Positioning（任务定位）

这个支线放在 `J2 Input` 之后，让学生把教室里的明暗变化变成可比较的读数；它只强化输入观察，不新增课程顶层模型。

## Experiment Definition（实验定义）

核心玩法：学生寻找教室里最亮、最暗、变化最大的地方，做一张光线地图。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Real Light → Sensor Reading → Record
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, light sensor module or teacher-prebuilt LDR divider, Serial Monitor
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只记录三个位置的光线读数：亮、暗、变化大。

唯一核心变量：读数变化。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；课堂统一光线模块 1 个；USB 数据线 1 根。默认 3.3V → VCC，GND → GND，AO → GPIO 34。
```

教师预配置：教师验证 AO 输出不超过 3.3V；学生只移动位置和记录读数。

学生边界：学生可以修改参数、观察反馈和记录结果；不能自行更换传感器、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若读数波动过大，只比较亮/暗两种场景。

## Student Feedback（学生反馈）

学生应获得即时反馈：明暗位置的读数是否真的不同，光线地图是否能解释教室里的亮区、暗区和变化区。反馈必须来自记录表和现场读数。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 如需升级到 PC、网页、Raspberry Pi 或无线通信，必须另行通过 gate。
