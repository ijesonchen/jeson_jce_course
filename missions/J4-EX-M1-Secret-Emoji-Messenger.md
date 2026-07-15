# J4-EX-M1 Secret Emoji Messenger（表情密语）

## Mission Positioning（任务定位）

这个支线放在 `J4 Communication` 之后，让学生用共同码本发送和解释短消息；它强化消息约定，不扩展成网络应用或协议选择课。

## Experiment Definition（实验定义）

核心玩法：两块 ESP32 组成“秘密电报站”。教师课前预配置 UART 有线半成品消息路径，发送端按共享码本发送 4 种短消息，例如 `EMOJI:HAPPY`、`EMOJI:SAD`、`EMOJI:HELP`、`EMOJI:WIN`；接收端收到后在 Serial Monitor 显示对应含义。

学生需要完成的不是学习某个有线或无线协议，而是设计一张双方都能理解的消息码本，并验证接收端是否按同一规则解释消息。

```text
Chosen Symbol → Message Format → Communication Channel → Receiver Interpretation → Feedback
```

## Hardware Contract（硬件契约）

本 Mission 只列与主线不同的支线器材差异；通用采购与安全边界见 `docs/03-Hardware-Kit.md`：

```text
ESP32 × 2；USB 数据线 × 2；课堂电脑 / Arduino IDE Serial Monitor；教师预接 TX/RX/GND UART 有线通信线；角色标签。
```

ESP32 使用 Arduino IDE 兼容开发方式。默认实现路径锁定为：

```text
两块 ESP32 + USB 供电 + Arduino IDE Serial Monitor + 教师预配置 UART 有线半成品消息
```

教师课前固定发送端、接收端、TX/RX/GND 连接、串口速率、示例程序和 4 条可工作的 `TYPE:VALUE` 消息。学生不在本 Mission 中比较 UART、ESP-NOW、Wi-Fi 或蓝牙，不现场配置公网、路由器、云服务或手机 App。

## Minimum Playable Version（最小可玩版本）

最小可玩版本：教师预配置两块 ESP32，一块作为发送端，一块作为接收端。学生只修改或选择 4 条短消息，填写消息码本，并观察接收端解释是否正确。

唯一核心变量：消息格式和双方约定。

## Default Hardware Configuration（默认硬件配置）

```text
发送端 ESP32 1 块；接收端 ESP32 1 块；USB 数据线 2 根；教师预接 TX/RX/GND 有线通信；Serial Monitor 用于观察两端日志。
默认不使用矩阵键盘、OLED、蜂鸣器或新增接收端输出器件。
```

教师预配置：教师课前完成两块 ESP32 的 UART 有线通信示例、端口识别、角色标签和一组可工作的 `TYPE:VALUE` 消息。默认两块 ESP32 分别通过 USB 供电，只连接教师确认的 TX/RX/GND 通信线，不连接两块板的 `5V`、`VIN` 或 `3V3`。

ESP-NOW 或其他无线消息只作为教师 fallback 或后续扩展：必须由教师课前完成配对、频道、示例验证和替代说明；学生任务仍只处理共享码本和消息约定，不比较通信方案，不配网。

学生边界：学生可以修改消息内容、设计码本、预测接收端解释和记录结果；不能自行更换通信协议、配网方式、供电方式或未验证引脚。

## 90-Minute Trim Rule（90 分钟裁剪规则）

若时间不足，只保留两块 ESP32 的串口日志和 4 条固定消息。矩阵键盘、OLED、蜂鸣器、无线消息和接收端新输出都不进入默认删减路径。

## Student Feedback（学生反馈）

学生应获得即时反馈：发送端是否发出、接收端是否收到、接收端解释是否符合共享码本、同伴是否能读懂暗号。反馈必须来自 Serial Monitor 日志和码本对照，不来自“老师说对了”。

## Boundaries（边界）

- 不把探索任务写成 Wi-Fi、ESP-NOW、UART 或蓝牙百科。
- 不现场引入未经 Kit 记录和教师预检查的显示屏、键盘或通信模块。
- 不要求学生配置路由器、公网、云平台或手机 App。
- 不让学生同时修改消息格式、通信方式和接收端规则。
- 不让学生自行更换供电方式、TX/RX 引脚、串口速率或未验证接线。
