# J4-EX-M2 Rescue Beacon Relay（救援信标）

## Mission Positioning（任务定位）

这个支线放在 `J4 Communication` 之后，让学生观察远端信标状态如何通过消息触发本地反馈；它强化发送端、消息、接收端解释和输出反馈，不追求无线原理细节。

## Experiment Definition（实验定义）

核心玩法：一块 ESP32 是“救援信标发送端”，另一块 ESP32 是“基地接收端”。发送端把远端状态写成固定消息：`BEACON:OK` 或 `BEACON:SOS`；接收端收到消息后先在 Serial Monitor 显示，再把 `BEACON:SOS` 解释成短报警反馈。

学生需要完成的不是做完整救援系统，而是解释“远端状态怎样通过消息被另一端知道并触发反馈”。

```text
Remote Beacon State → Sender Message → UART Link → Receiver Interpretation → Alert Feedback
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32 × 2；USB 数据线 × 2；课堂电脑 / Serial Monitor；教师预配置 TX/RX/GND 有线 UART 半成品；可选接收端 LED + 电阻。
```

ESP32 使用 Arduino IDE 兼容开发方式。默认实现路径锁定为“两块 ESP32 + USB 供电 + Serial Monitor + 教师预配置 UART 有线半成品”。无线或 ESP-NOW 只作为教师课前验证过的 fallback / 后续扩展，不进入学生默认路径，也不让学生现场配置无线。

最小版本不需要真实传感器。发送端状态由教师预置变量或发送端 Serial Monitor 输入 `OK` / `SOS` 切换；学生观察的是状态、消息、接收端解释和反馈是否一致。

## Minimum Playable Version（最小可玩版本）

最小可玩版本：发送端只在 `OK` 和 `SOS` 两种状态之间切换；接收端在 Serial Monitor 显示收到的 `BEACON:OK` 或 `BEACON:SOS`，并在 `SOS` 时触发一个短反馈。默认反馈证据以 Serial Monitor 日志为主；接收端 LED 短闪只作为可选可见反馈。

唯一核心变量：远端状态如何通过消息触发接收端反馈。

## Default Hardware Configuration（默认硬件配置）

```text
发送端 ESP32 1 块；接收端 ESP32 1 块；USB 数据线 2 根；Serial Monitor 用于观察两端日志；
教师预配置 A TX2 GPIO 17 → B RX2 GPIO 16，A GND ↔ B GND；
可选：接收端 GPIO 23 LED 短反馈。
```

若复用 `J4-M2` 的两块板有线半成品，反向 TX/RX 线可以保留，但本 Mission 默认只观察发送端到接收端的一条消息路径。不连接两块 ESP32 的 `5V`、`VIN` 或 `3V3` 电源脚，两块板分别由 USB 供电。

教师预配置：教师课前完成两块 ESP32 的通信示例、角色标签、端口记录、两端 Serial Monitor 观察方式和 `BEACON:OK` / `BEACON:SOS` 基准程序。若使用接收端 LED，教师预先确认 GPIO、电阻、LED 方向和短反馈程序。

学生边界：学生可以预测消息、观察两端日志、定位发送 / 消息 / 接收 / 解释 / 输出哪一段出问题，并在教师允许时只通过发送端 Serial Monitor 输入 `OK` 或 `SOS`。学生不能自行更换通信协议、无线配置、消息格式、传感器供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若时间不足，只保留 `OK / SOS` 两种状态和 Serial Monitor 反馈，不接传感器，不接 LED。若教师预配置 UART 有线半成品临时不可用，可以使用教师提前录制的两端日志完成模型观察；无线只作为教师已验证 fallback / 扩展演示，不改学生默认路径。

## Student Feedback（学生反馈）

学生应获得即时反馈：发送端是否发出、基地是否收到、接收端是否把 `SOS` 解释成报警、消息和反馈是否一致、故障位置是否能被定位。反馈必须来自发送端日志、接收端日志或可选接收端 LED 短反馈。

## Boundaries（边界）

- 不做公网救援系统、云平台、手机 App、GPS 定位或真实救援流程。
- 默认不使用无线、ESP-NOW、Wi-Fi、蓝牙或配网；无线只作为教师已验证 fallback / 后续扩展。
- 默认不接震动传感器、倾斜传感器、按钮、GPS、蜂鸣器或第三块设备。
- 不让学生同时修改远端状态来源、通信方式、消息格式、接收端解释规则和报警输出。
- 不让学生改协议、改无线配置、改传感器供电或尝试未验证引脚。
- 不把 J4 探索任务提前变成 J5 完整系统项目或产品化报警器。
