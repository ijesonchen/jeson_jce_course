# ESP32 Arduino IDE Quickstart

## 目的

本文件是 Foundation 课程使用 ESP32 和 Arduino IDE 的最小入门说明。它面向教师和助教，默认读者有电子和编程经验，但不一定熟悉 ESP32、Arduino IDE 或本课程的实验流程。

本文件不替代官方文档，也不讲完整 ESP32 / Arduino API。它只说明在 Windows 下完成 Foundation Lesson 所需的最小流程：

```text
安装 Arduino IDE → 安装 ESP32 board package → 连接 ESP32 → 选择 Board / Port → 上传程序 → 观察输出
```

## 推荐环境

| 项目 | 推荐 |
| --- | --- |
| 操作系统 | Windows 10 或更新版本，64-bit |
| 软件 | Arduino IDE 2 |
| 开发板 | 课堂统一 ESP32 DevKit 或等价开发板 |
| 连接线 | 与 ESP32 匹配的 USB 数据线 |
| 早期供电 | USB 给 ESP32 供电 |

请从 Arduino 官方 Software 页面下载 Arduino IDE。不要使用来源不明的“绿色版”“免安装版”或修改版。ESP32 board package 由教师课前统一安装并验证，不让学生在课堂中处理开发环境配置。

Waveshare 的 ESP32 Arduino 与 MicroPython 教程都提醒：ESP32 教程的核心逻辑通常适用于多种 ESP32 开发板，但不同开发板的引脚编号、板载 LED、RGB LED 和外设资源可能不同。运行任何硬件示例前，必须对照课堂实际开发板的引脚图，确认并修改代码中的 GPIO 编号。

参考：

- Arduino Software: https://www.arduino.cc/en/software/
- Downloading and installing the Arduino IDE 2: https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-downloading-and-installing/
- Espressif Arduino ESP32: https://docs.espressif.com/projects/arduino-esp32/en/latest/

## Windows 下安装 Arduino IDE

1. 打开 Arduino Software 页面。
2. 下载 Windows 版本的 Arduino IDE 2。
3. 运行安装文件。
4. 按安装向导完成安装。
5. 打开 Arduino IDE。

如果是学校机房或受管理电脑，建议课前由教师或管理员统一安装和测试。

## 安装 ESP32 board package

教师课前应完成 ESP32 board package 安装，并在每台课堂电脑上上传一次最小程序。

Arduino IDE 中的最小检查项：

```text
Board package: esp32 by Espressif Systems
Board: ESP32 Dev Module
Port: 插拔 ESP32 后在 Tools > Port 中新增的 COM 端口
Serial Monitor: 9600
```

如果课堂板型不统一，必须先固定一套教师验证过的 Board / Port 选择说明。不要让学生在课堂上猜测板型。

### 课堂最终填写表

课堂默认使用 `ESP32 Dev Module` 作为 Arduino IDE 的 Board 菜单项，并在每台课堂电脑上验证一次。如果实际采购板在 IDE 中必须选择其他菜单名，教师应在课前统一替换本表，不在课堂现场让学生猜。

| 项目 | 课堂固定值 |
| --- | --- |
| Board package | `esp32 by Espressif Systems` |
| Board | `ESP32 Dev Module` |
| Port | 插拔 ESP32 后在 `Tools > Port` 中新增的 COM 端口 |
| Upload Speed | 使用 Arduino IDE 默认值；如课堂板要求固定速度，由教师课前统一设置 |
| Serial Monitor | `9600` |

如果后续采购或替换为 ESP32-S3、ESP32-C3、ESP32-C6 等不同板型，本表必须重新验证。GPIO 23、GPIO 18、GPIO 5、GPIO 19、GPIO 27、GPIO 34 是本课程的课堂固定选择，不是所有 ESP32 教程都通用的“默认引脚”。

### 课程额外库

J1-M3 舵机 Lesson 使用 `ESP32Servo`。教师课前需要在 Arduino IDE Library Manager 中安装并验证该库，确认 `#include <ESP32Servo.h>` 的示例代码可以编译上传。

## 连接 ESP32

1. 用 USB 数据线连接 ESP32 和电脑。
2. 确认开发板上的电源指示灯亮起。
3. 打开 Arduino IDE。
4. 在 IDE 中选择正确的开发板和端口。

在 Arduino IDE 中通常需要确认两件事：

```text
Board: ESP32 Dev Module
Port: 对应 ESP32 的 COM 端口
```

如果端口没有出现，优先检查：

- USB 线是否是数据线，不只是充电线。
- 开发板是否直接连接电脑，而不是接在不稳定的 USB Hub 上。
- 是否需要重新插拔开发板。
- 是否有其他软件占用了串口。

参考：

- Select board and port in Arduino IDE: https://support.arduino.cc/hc/en-us/articles/4406856349970-Select-board-and-port-in-Arduino-IDE
- ESP32 troubleshooting: https://docs.espressif.com/projects/arduino-esp32/en/latest/troubleshooting.html

## 上传最小程序

Arduino IDE 中的程序通常叫 sketch。早期课程只需要知道：

- `setup()`：开发板启动后先运行一次。
- `loop()`：之后不断重复运行。
- `pinMode(pin, OUTPUT)`：把某个 GPIO 设为输出。
- `digitalWrite(pin, HIGH)`：让这个输出点进入高电平状态。
- `digitalWrite(pin, LOW)`：让这个输出点进入低电平状态。

J1-M1-L1 使用固定 GPIO 23 控制外接 LED：

```cpp
const int ledPin = 23;

void setup() {
  pinMode(ledPin, OUTPUT);
}

void loop() {
  digitalWrite(ledPin, HIGH);
}
```

上传流程：

1. 在 Arduino IDE 中打开或输入程序。
2. 确认 Board 是 `ESP32 Dev Module`，或教师课前统一指定的 ESP32 Board 菜单项。
3. 确认 Port 是插拔 ESP32 后新增的 COM 端口。
4. 点击 Upload。
5. 等待 IDE 显示上传完成。
6. 观察外接 LED 是否按预期变化。

## 板载 LED 与外接 LED

不同 ESP32 开发板的板载 LED 并不统一。有些板没有可直接使用的板载 LED，有些板的板载 LED 引脚也不同。因此本课程 J1-M1-L1 默认观察外接 LED。

不要把“板载 LED 亮了”当成“外接 LED 电路一定正确”。外接 LED 仍然需要检查：

- GPIO 23 是否接到电阻。
- 电阻是否接到 LED 正极。
- LED 负极是否接到 GND。
- LED 方向是否正确。

## 常见问题

| 现象 | 先检查什么 |
| --- | --- |
| IDE 找不到端口 | USB 线是否为数据线，开发板是否通电，是否重新插拔 |
| 上传失败 | Board / Port 是否选对，串口是否被其他软件占用 |
| 外接 LED 不亮 | 外接 LED 方向、电阻位置、GPIO 23、GND |
| 改程序后没有变化 | 是否重新 Upload，是否上传到正确开发板 |
| 学生不知道看哪里 | 先让学生只观察外接 LED，不要求看串口日志 |

## 课前 smoke test

教师不用把这些测试讲给学生，但应在课前确认同一套电脑、数据线和 ESP32 能完成下面几件事：

| 测试 | 固定项 | 通过标准 |
| --- | --- | --- |
| LED 输出 | GPIO 23 | 外接 LED 能亮灭 |
| 串口输出 | `Serial.begin(9600)` | Serial Monitor 能看到文字 |
| ADC 输入 | GPIO 34 | 只接 0–3.3V 范围内的模拟信号，`analogRead(34)` 有变化 |
| 舵机编译 | `ESP32Servo` | `#include <ESP32Servo.h>` 能编译上传 |
| 距离输入 | Trig GPIO 5，Echo 经分压/转换到 GPIO 19 | HC-SR04 读数能随近远变化 |

## MicroPython 位置

ESP32 也可以运行 MicroPython，但它需要固件部署、REPL、板上文件和不同工具链。Foundation 默认路径不使用 MicroPython，也不在 J1–J3 与 Arduino IDE 并行维护两套学生代码。

MicroPython 可以作为后续“运行时迁移”扩展：同一块 ESP32、同样的 GPIO 输入输出关系，用 REPL 或 Python 文件重新体验。是否新增独立 MicroPython Quickstart，应在 post-pilot 或后续卷中单独确认。

Waveshare 的 MicroPython 教程使用 Thonny IDE 路线，并同样强调不同 ESP32 开发板的引脚和板载资源差异。若后续引入 MicroPython，应作为独立运行时迁移单元，而不是在当前 Arduino IDE Lesson 中同时提供第二套学生操作路径。

## 与课程的关系

本文件只解决“如何让 ESP32 能被 Arduino IDE 用于课堂”。Lesson 正文仍需要写清本节具体实验配置、接线图、学生操作步骤和故障排查表。

在 J1-M1-L1 中，ESP32 的角色很简单：

```text
Program Rule → ESP32 GPIO 23 → LED → Visible Light
```

教师不需要在第一节课解释完整 ESP32 架构、Wi-Fi、蓝牙、Bootloader、寄存器或完整 API。

## 官方参考

- Arduino Software: https://www.arduino.cc/en/software/
- Install Arduino IDE 2: https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-downloading-and-installing/
- Espressif Arduino ESP32: https://docs.espressif.com/projects/arduino-esp32/en/latest/
- ESP32 troubleshooting: https://docs.espressif.com/projects/arduino-esp32/en/latest/troubleshooting.html
- Waveshare ESP32 tutorials intro: https://docs.waveshare.net/ESP32-Tutorials-Intro
- Waveshare ESP32 Arduino tutorials: https://docs.waveshare.net/ESP32-Arduino-Tutorials
- Waveshare ESP32 MicroPython tutorials: https://docs.waveshare.net/ESP32-MicroPython-Tutorials
