# J1-EX-M2 Emotion Buzzer（情绪蜂鸣器）

## Mission Positioning（任务定位）

这个支线放在 `J1 Output` 之后，让学生设计两个能被同伴分辨的提示音；它只强化“输出模式需要被人识别”，不替代主线 Mission。

## Experiment Definition（实验定义）

核心玩法：学生设计 A / B 两种声音提示，让同伴只凭盲听判断是哪一种提示。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Buzzer Pattern → Blind Listen → Peer Recognition
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, active buzzer module, USB data cable
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只做两种可区分提示音，并完成同伴盲听记录。

唯一核心变量：声音模式是否足够可区分。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；3.3V-compatible 低电流有源蜂鸣器或模块 1 个；USB 数据线 1 根。2-pin 低电流有源蜂鸣器：GPIO 18 → +，- → GND；3-pin 有源蜂鸣器模块：S → GPIO 18，VCC → ESP32 3V3，GND → GND。课堂只选一种固定配置。
```

教师预配置：教师课前实测蜂鸣器电流和响度，并固定本班使用 2-pin 或 3-pin 配置；学生只改响声次数、长度和间隔。

学生边界：学生可以修改参数、观察反馈和记录结果；不能自行更换传感器、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若声音不稳定，退回教师演示，不增加传感器。

## Student Feedback（学生反馈）

学生应获得即时反馈：A / B 两种声音提示是否能被同伴盲听区分。反馈必须来自声音观察、同伴猜测记录和修订表。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 如需升级到 PC、网页、Raspberry Pi 或无线通信，必须另行通过 gate。
