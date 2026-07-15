# J3-EX-M2 Password Gate（密码门）

## Mission Positioning（任务定位）

这个支线放在 `J3 Transform` 之后，让学生用按键序列触发不同反馈；它只强化状态和规则，不引入完整安全系统。

## Experiment Definition（实验定义）

核心玩法：学生做一个简易密码门：输入正确序列才触发通过反馈。

学生需要完成的不是记住器件知识，而是做出一个能被自己和同伴观察、测试、解释的小功能。

```text
Key Sequence → State Rule → Feedback
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32, matrix keypad, LED or buzzer, optional servo with teacher-checked power
```


## Minimum Playable Version（最小可玩版本）

最小可玩版本：只读取一个按键并判断是否等于教师指定按键。

唯一核心变量：序列规则的最小入口。

## Default Hardware Configuration（默认硬件配置）

```text
ESP32 1 块；矩阵键盘 1 个；LED 或蜂鸣器 1 个；USB 数据线 1 根。
```

教师预配置：教师预先完成键盘库和引脚映射；学生先只改目标按键。舵机不进入默认版本。

学生边界：学生可以修改参数、观察反馈和记录结果；不能自行更换传感器、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若 90 分钟不足，不做多位密码，只做单键正确/错误反馈。

## Student Feedback（学生反馈）

学生应获得即时反馈：正确按键是否触发成功反馈，错误按键是否触发失败反馈，状态规则是否能解释两种结果。反馈必须来自按键记录和成功 / 失败输出。

## Boundaries（边界）

- 只记录本任务需要的器件作用，不扩写成器件百科。
- 只允许使用本任务列出的器材和教师预检查过的接线。
- 不现场追加未进入 Kit 记录的传感器、供电方式或通信方式。
- 如需升级到 PC、网页、Raspberry Pi 或无线通信，必须另行通过 gate。
