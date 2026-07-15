# ESP32 Arduino IDE Quickstart（快速入门）

## Purpose（用途）

本文件是 Foundation 课程使用 ESP32 和 Arduino IDE 的最小入门说明。它面向教师和助教，默认读者有电子和编程经验，但不一定熟悉 ESP32、Arduino IDE 或本课程的实验流程。

本文件不替代官方文档，也不讲完整 ESP32 / Arduino API。它只说明在 Windows 下完成 Foundation Lesson 所需的最小流程：

```text
安装 Arduino IDE → 安装 ESP32 board package → 连接 ESP32 → 选择 Board / Port → 上传程序 → 观察输出
```

## Recommended Environment（推荐环境）

| 项目 | 推荐 |
| --- | --- |
| 操作系统 | Windows 10 或更新版本，64-bit |
| 软件 | Arduino IDE 2 |
| 开发板 | 课堂统一 ESP32 DevKit 或等价开发板 |
| 连接线 | 与 ESP32 匹配的 USB 数据线 |
| 串口芯片 | 课前向销售商确认，例如 CP2102 / CP210x、CH340 / CH9102，或新版板卡的 native USB |
| 早期供电 | USB 给 ESP32 供电 |

请从 Arduino 官方 Software 页面下载 Arduino IDE。不要使用来源不明的“绿色版”“免安装版”或修改版。ESP32 board package 由教师课前统一安装并验证，不让学生在课堂中处理开发环境配置。

Waveshare 的 ESP32 Arduino 与 MicroPython 教程都提醒：ESP32 教程的核心逻辑通常适用于多种 ESP32 开发板，但不同开发板的引脚编号、板载 LED、RGB LED 和外设资源可能不同。运行任何硬件示例前，必须对照课堂实际开发板的引脚图，确认并修改代码中的 GPIO 编号。

参考：

- Arduino Software: https://www.arduino.cc/en/software/
- Downloading and installing the Arduino IDE 2: https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-downloading-and-installing/
- Change the language in Arduino IDE: https://support.arduino.cc/hc/en-us/articles/4403365287826-Change-the-language-in-Arduino-IDE
- Espressif Arduino ESP32: https://docs.espressif.com/projects/arduino-esp32/en/latest/

## Install Arduino IDE on Windows（在 Windows 上安装 Arduino IDE）

1. 打开 Arduino Software 页面。
2. 下载 Windows 版本的 Arduino IDE 2。
3. 运行安装文件。
4. 按安装向导完成安装。
5. 打开 Arduino IDE。

如果是学校机房或受管理电脑，建议课前由教师或管理员统一安装和测试。

### Switch to Chinese UI（切换中文界面）

Arduino IDE 2 支持切换界面语言。教师课前可先切到中文，降低学生和助教找菜单的负担。

1. 打开 `File > Preferences`。
2. 找到 `Language`。
3. 选择 `中文`。
4. 点击 `OK` 或关闭设置窗口。
5. 重启 Arduino IDE。

注意：Arduino IDE 的主界面可以切换语言，但第三方工具输出、编译日志和部分插件文字可能仍显示英文。课堂材料中应同时写出关键英文菜单名，方便不同电脑对照。

## Install ESP32 Board Package（安装 ESP32 Board Package）

教师课前应完成 ESP32 board package 安装，并在每台课堂电脑上上传一次最小程序。

### Add Boards Manager URL（添加 Boards Manager URL）

Arduino IDE 默认不一定包含 ESP32。需要先添加 Espressif 的开发板管理器地址。

1. 打开 `File > Preferences`。
2. 找到 `Additional Boards Manager URLs`。
3. 根据网络环境添加一个稳定地址：

| 环境 | URL |
| --- | --- |
| 默认 / 国际网络 | `https://espressif.github.io/arduino-esp32/package_esp32_index.json` |
| 中国大陆网络可选镜像 | `https://jihulab.com/esp-mirror/espressif/arduino-esp32/-/raw/gh-pages/package_esp32_index_cn.json` |

如果这个输入框里已有其他 URL，用逗号或单独列表保留原有地址，不要直接覆盖。添加完成后点击 `OK`。

### Install ESP32 in Boards Manager（在 Boards Manager 中安装 ESP32）

1. 打开 `Tools > Board > Boards Manager`，或点击左侧 Boards Manager 图标。
2. 搜索 `esp32`。
3. 找到 `esp32 by Espressif Systems`。
4. 点击 Install。
5. 如果使用中国大陆镜像，优先选择可用的 `-cn` 后缀版本；后续版本更新也按该镜像手动确认。
6. 安装完成后重启 Arduino IDE。

如果安装失败，先检查网络、代理和 URL 是否完整。不要在课堂现场让学生处理 board package 安装；应由教师或管理员课前完成。

Arduino IDE 中的最小检查项：

```text
Board package: esp32 by Espressif Systems
Board: ESP32 Dev Module
Port: 插拔 ESP32 后在 Tools > Port 中新增的 COM 端口
Serial Monitor: 9600
```

如果课堂板型不统一，必须先固定一套教师验证过的 Board / Port 选择说明。不要让学生在课堂上猜测板型。

### Classroom Final Fill-in Table（课堂最终填写表）

课堂默认使用 `ESP32 Dev Module` 作为 Arduino IDE 的 Board 菜单项，并在每台课堂电脑上验证一次。如果实际采购板在 IDE 中必须选择其他菜单名，教师应在课前统一替换本表，不在课堂现场让学生猜。

| 项目 | 课堂固定值 |
| --- | --- |
| Board package | `esp32 by Espressif Systems` |
| Board | `ESP32 Dev Module` |
| Port | 插拔 ESP32 后在 `Tools > Port` 中新增的 COM 端口 |
| Upload Speed | 使用 Arduino IDE 默认值；如课堂板要求固定速度，由教师课前统一设置 |
| Serial Monitor | `9600` |

如果后续采购或替换为 ESP32-S3、ESP32-C3、ESP32-C6 等不同板型，本表必须重新验证。GPIO 23、GPIO 18、GPIO 5、GPIO 19、GPIO 27、GPIO 34 是本课程的课堂固定选择，不是所有 ESP32 教程都通用的“默认引脚”。

### Extra Course Libraries（课程额外库）

J1-M3 舵机 Lesson 使用 `ESP32Servo`。教师课前需要在 Arduino IDE Library Manager 中安装并验证该库，确认 `#include <ESP32Servo.h>` 的示例代码可以编译上传。

## Connect ESP32（连接 ESP32）

1. 用 USB 数据线连接 ESP32 和电脑。
2. 确认开发板上的电源指示灯亮起。
3. 打开 Arduino IDE。
4. 在 IDE 中选择正确的开发板和端口。

课前先向销售商确认开发板的 USB 转串口芯片型号，或查看板卡资料 / 芯片丝印。常见情况包括：

| 串口芯片 / 连接方式 | 课堂处理 |
| --- | --- |
| CP2102 / CP210x | 可能需要 Silicon Labs CP210x VCP 驱动 |
| CH340 / CH9102 | 可能需要对应厂商驱动或销售商提供的驱动 |
| native USB | 部分 ESP32-S3 / C3 等板卡可能不使用独立 USB-UART 芯片，需按板卡说明选择端口 |

在 Arduino IDE 中通常需要确认两件事：

```text
Board: Tools > Board > ESP32 Arduino > ESP32 Dev Module
Port: Tools > Port > 插拔 ESP32 后新增的 COM 端口
```

Windows 上端口可能显示为 `COM3 Serial Port (USB)`、`COM4` 或类似名称。`COM3` 只是示例，实际编号以电脑显示为准。选择端口时，最稳妥的方法是先拔下 ESP32，查看端口列表；再插上 ESP32，选择新出现的端口。

如果端口没有出现，优先检查：

- USB 线是否是数据线，不只是充电线。
- 开发板是否直接连接电脑，而不是接在不稳定的 USB Hub 上。
- 是否需要重新插拔开发板。
- Windows 设备管理器里是否出现 USB-UART Bridge，或是否带黄色叹号。
- 是否有其他软件占用了串口。
- 是否需要安装对应串口驱动。

### CP2102 / CP210x Driver Check（CP2102 / CP210x 驱动排查）

如果销售商确认板卡使用 CP2102 / CP210x，连接 USB 后 Windows 设备管理器中通常应看到类似：

```text
Silicon Labs CP210x USB to UART Bridge (COMx)
```

如果设备出现在 `其他设备`，或带黄色叹号，说明驱动可能有问题。处理顺序：

1. 打开 Silicon Labs 官方 CP210x VCP 驱动下载页，选择适合 Windows 的驱动包。当前可选 `CP210x Universal Windows Driver`（v11.5.0，12/31/2025）。
2. 拔下 ESP32，再重新插上。
3. 重启 Arduino IDE。
4. 如果端口仍不出现，重启电脑。
5. 若仍失败，换一根已验证的数据线和电脑 USB 口。
6. 仍无法解决时，联系开发板销售商或技术支持，确认板卡型号、串口芯片和驱动版本。

CP210x 驱动下载页：

- Silicon Labs CP210x VCP Drivers: https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers?tab=downloads

如果板卡使用 CH340 / CH9102，不要安装 CP210x 驱动来解决问题；应按销售商确认的芯片型号安装对应驱动。

参考：

- Select board and port in Arduino IDE: https://support.arduino.cc/hc/en-us/articles/4406856349970-Select-board-and-port-in-Arduino-IDE
- ESP32 troubleshooting: https://docs.espressif.com/projects/arduino-esp32/en/latest/troubleshooting.html

## Upload the Minimal Program（上传最小程序）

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
4. 先点击左上角对号按钮 `Verify` / `验证`。
5. 如果验证通过，再点击左上角右箭头按钮 `Upload` / `上传`。
6. 等待 IDE 显示上传完成。
7. 观察外接 LED 是否按预期变化。

### Verify First, Then Upload（先验证，再上传）

开发时建议先点 `Verify` / `验证`，再点 `Upload` / `上传`。

`Verify` 只做编译和语法检查，不会把程序写入 ESP32。它能帮助教师和学生先发现括号、分号、库文件、变量名或板卡 package 的问题。验证结束后，Arduino IDE 通常会显示类似：

```text
Sketch uses 230000 bytes (17%) of program storage space. Maximum is 1310720 bytes.
Global variables use 21000 bytes (6%) of dynamic memory, leaving 306680 bytes for local variables. Maximum is 327680 bytes.
```

这些信息说明程序已经能被编译，并告诉你大约用了多少存储空间和动态内存。早期课程不需要解释完整内存结构，只要知道：出现这类存储使用情况，通常表示编译已经通过。

`Upload` 会先重新编译一次，然后尝试连接 ESP32，把编译后的程序写入开发板。上传过程中可能看到类似输出：

```text
Global variables use 21000 bytes (6%) of dynamic memory, leaving 306680 bytes for local variables. Maximum is 327680 bytes.
esptool.py v4.x
Serial port COM3
Connecting...
Chip is ESP32-D0WD-V3 (revision v3.1)
Uploading stub...
Writing at 0x00010000... (100 %)
Hash of data verified.
Hard resetting via RTS pin...
```

这些输出可以按下面理解：

| 输出片段 | 发生了什么 |
| --- | --- |
| `Global variables use ... Maximum is 327680 bytes` | 编译完成，并显示程序使用了多少动态内存 |
| `Serial port COM3` / `Connecting...` | IDE 正在通过所选串口连接 ESP32；`COM3` 只是示例，以本机端口为准 |
| `Chip is ESP32...` | 电脑已经识别到 ESP32 芯片，并读到芯片信息 |
| `Uploading...` / `Writing...` | IDE 正在把程序写入开发板的闪存 |
| `Hash of data verified.` | 写入后的数据校验通过，说明程序内容写入成功 |
| `Hard resetting via RTS pin...` | IDE 通过串口控制线让 ESP32 自动重启，开始运行新程序 |

看到 `Hard resetting via RTS pin...` 后，通常表示上传已经正常完成，开发板已经重启。这个阶段一般不会再继续输出新的上传日志；接下来应观察外接 LED、串口监视器或 Lesson 指定的现象是否符合预期。

## On-board LED and External LED（板载 LED 与外接 LED）

不同 ESP32 开发板的板载 LED 并不统一。有些板没有可直接使用的板载 LED，有些板的板载 LED 引脚也不同。因此本课程 J1-M1-L1 默认观察外接 LED。

不要把“板载 LED 亮了”当成“外接 LED 电路一定正确”。外接 LED 仍然需要检查：

- GPIO 23 是否接到电阻。
- 电阻是否接到 LED 正极。
- LED 负极是否接到 GND。
- LED 方向是否正确。

## FAQ（常见问题）

| 现象 | 先检查什么 |
| --- | --- |
| IDE 找不到端口 | USB 线是否为数据线，开发板是否通电，插拔前后是否出现新 COM 端口，设备管理器是否有 USB-UART Bridge 或黄色叹号 |
| 端口列表为空 | 优先按驱动 / 数据线 / USB 口排查；CP2102 / CP210x 板卡参考上面的驱动步骤 |
| 上传失败 | Board / Port 是否选对，串口是否被其他软件占用，是否需要重新插拔后再上传 |
| 外接 LED 不亮 | 外接 LED 方向、电阻位置、GPIO 23、GND |
| 改程序后没有变化 | 是否重新 Upload，是否上传到正确开发板 |
| 学生不知道看哪里 | 先让学生只观察外接 LED，不要求看串口日志 |

## Pre-class Smoke Test（课前 Smoke Test）

教师不用把这些测试讲给学生，但应在课前确认同一套电脑、数据线和 ESP32 能完成下面几件事：

| 测试 | 固定项 | 通过标准 |
| --- | --- | --- |
| LED 输出 | GPIO 23 | 外接 LED 能亮灭 |
| 串口输出 | `Serial.begin(9600)` | Serial Monitor 能看到文字 |
| ADC 输入 | GPIO 34 | 只接 0–3.3V 范围内的模拟信号，`analogRead(34)` 有变化 |
| 舵机编译 | `ESP32Servo` | `#include <ESP32Servo.h>` 能编译上传 |
| 距离输入 | Trig GPIO 5，Echo 经分压/转换到 GPIO 19 | HC-SR04 读数能随近远变化 |

## MicroPython Position（MicroPython 位置）

ESP32 也可以运行 MicroPython，但它需要固件部署、REPL、板上文件和不同工具链。Foundation 默认路径不使用 MicroPython，也不在 J1–J3 与 Arduino IDE 并行维护两套学生代码。

MicroPython 可以作为后续“运行时迁移”扩展：同一块 ESP32、同样的 GPIO 输入输出关系，用 REPL 或 Python 文件重新体验。是否新增独立 MicroPython Quickstart，应在 post-pilot 或后续卷中单独确认。

Waveshare 的 MicroPython 教程使用 Thonny IDE 路线，并同样强调不同 ESP32 开发板的引脚和板载资源差异。若后续引入 MicroPython，应作为独立运行时迁移单元，而不是在当前 Arduino IDE Lesson 中同时提供第二套学生操作路径。

## Relationship to the Course（与课程的关系）

本文件只解决“如何让 ESP32 能被 Arduino IDE 用于课堂”。Lesson 正文仍需要写清本节具体实验配置、接线图、学生操作步骤和故障排查表。

在 J1-M1-L1 中，ESP32 的角色很简单：

```text
Program Rule → ESP32 GPIO 23 → LED → Visible Light
```

教师不需要在第一节课解释完整 ESP32 架构、Wi-Fi、蓝牙、Bootloader、寄存器或完整 API。

## Official References（官方参考）

- Arduino Software: https://www.arduino.cc/en/software/
- Install Arduino IDE 2: https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-downloading-and-installing/
- Change the language in Arduino IDE: https://support.arduino.cc/hc/en-us/articles/4403365287826-Change-the-language-in-Arduino-IDE
- Espressif Arduino ESP32: https://docs.espressif.com/projects/arduino-esp32/en/latest/
- Espressif Arduino ESP32 installing guide: https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html
- ESP32 troubleshooting: https://docs.espressif.com/projects/arduino-esp32/en/latest/troubleshooting.html
- Silicon Labs CP210x VCP Drivers: https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers?tab=downloads
- Waveshare ESP32 tutorials intro: https://docs.waveshare.net/ESP32-Tutorials-Intro
- Waveshare ESP32 Arduino tutorials: https://docs.waveshare.net/ESP32-Arduino-Tutorials
- Waveshare ESP32 MicroPython tutorials: https://docs.waveshare.net/ESP32-MicroPython-Tutorials
