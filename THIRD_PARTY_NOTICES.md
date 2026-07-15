# Third-party Notices（第三方说明）

本文件记录课程中提到或依赖的第三方工具、库、开发板、API 和学习平台相关生态。这个清单不是完整法律清单，而是公开快照中的依赖说明和归属提示。

本项目许可证不会重新授权第三方组件。每个第三方组件仍遵循其自身许可证和使用条款。

## Development Tools（开发工具）

| 组件 | 在本项目中的用途 | 说明 |
| --- | --- | --- |
| Arduino IDE | ESP32 Lesson 的默认课堂上传和串口观察工具 | 下载方式和许可条款以 Arduino 官方说明为准 |
| Arduino language / API | 用于课程代码片段和 sketch | 课程使用常见 Arduino 风格示例和 API |
| ESP32 Arduino core | 编译和上传 ESP32 sketch 所需的开发板支持包 | 由 ESP32 Arduino 生态提供 |

## Hardware Platforms and Libraries（硬件平台和库）

| 组件 | 在本项目中的用途 | 说明 |
| --- | --- | --- |
| ESP32 development boards | Foundation 默认微控制器实现 | 开发板厂商和 USB 转串口芯片可能不同 |
| ESP-NOW / Wi-Fi APIs | 用于教师预配置的 J4 通信 artifacts | Lesson 将 Wi-Fi 设置和无线细节保持在教师控制范围内 |
| `WiFi.h`、`esp_now.h` | 在需要时由 ESP32 教师 sketch 引入 | 由 ESP32 Arduino core 提供 |
| ESP32Servo 或等价舵机库 | 舵机示例需要 ESP32 兼容 API 时使用 | 安装方式和许可条款取决于实际选择的库包 |

## Classroom Materials（课堂材料）

LED、电阻、按钮、传感器、蜂鸣器、面包板、杜邦线、舵机、干簧管模块、倾斜传感器和超声波传感器等常见元件属于通用课堂材料。课程提到某个元件，不代表推荐或背书特定厂商。

## Reuse and Attribution Guidance（复用和归属建议）

复用或改编本课程时：

- 保留本项目许可证说明，并随复制或改编材料一起提供。
- 如果你的版本仍依赖相关工具、库或硬件生态，保留对应第三方说明。
- 如果新增库、开发板包、图片、worksheet、dataset 或代码依赖，在本文件或等价 notice 文件中记录。
- 不要在公开示例中包含厂商账号、课堂隐私数据或内部环境路径。
