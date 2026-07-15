# J5-EX-M1-L1 Door State Becomes Input（门状态变成输入）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 门的开 / 关状态怎样变成系统可以读取的输入 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 磁铁接近 / 离开成为二态输入状态 |
| 主要产出 | 门状态输入记录表、磁力输入链路图、一次预测说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出干簧管模块是门状态系统的输入设备，磁铁位置是现实世界变化。
2. 区分真实门状态、磁铁近 / 远、ESP32 读到的 `HIGH` / `LOW`。
3. 在移动磁铁前，预测输入读数和 LED 状态反馈会怎样变化。
4. 记录“磁铁靠近”和“磁铁离开”两种状态下的串口证据。
5. 画出 `Door Position → Magnet Near/Away → Reed Switch Input → LED State Feedback`。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-EX-M1 Magnetic Door Guard` 的最小硬件路径：ESP32 + 干簧管模块 + 磁铁 + LED。
- 教师课前确认 Arduino IDE、Board / Port、上传程序和 Serial Monitor 可用。
- 准备一套可工作的 ESP32 + 干簧管模块 + LED 示例系统。
- 教师固定干簧管模块供电、信号引脚、有效距离和磁铁方向，并在白板上写清本班固定读数方向：磁铁靠近时读到 `LOW` 还是 `HIGH`。
- 默认使用教师预搭建或半成品接线；学生只移动磁铁或模拟门板，不自行更换传感器、供电方式或未验证引脚。
- 准备纸板小门、胶带或夹子，用来固定磁铁和模块距离。不要把器材安装到真实门锁、门框或安全设施上。
- 准备备用干簧管模块、磁铁、LED、电阻、跳线、USB 数据线和 1-2 块备用 ESP32。

本节默认只使用 LED 作为状态反馈。蜂鸣器不进入学生实验；如教师需要演示“同一个输入状态也可以换成声音反馈”，只能使用课前确认的 3.3V 兼容、低电流有源蜂鸣器模块，低音量、短响，由教师操作，不让学生自行接线或改成持续报警。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 干簧管传感器模块，默认首选，不和霍尔模块同节比较 |
| 输入引脚 | GPIO 27 |
| 输入接法 | `VCC → 3V3`，`GND → GND`，`Signal / DO → GPIO 27` |
| 磁铁 | 教师确认方向和有效距离的普通小磁铁 |
| 状态约定 | 本节固定：磁铁靠近 = 门关上；磁铁离开 = 门打开 |
| 输出设备 | 外接 5mm LED，作为状态反馈，不作为报警器 |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 观察证据 | 外接 LED 和 Serial Monitor，固定 `9600` |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

如果课堂干簧管模块标注不是 `Signal / DO`，教师课前统一替换为本班模块上的实际信号端名称。学生不根据线色猜测 VCC、GND 或信号端。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 干簧管模块 + LED 示例系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 读取磁力输入并运行状态反馈程序 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| 干簧管传感器模块 | 每组 1 个，每 5 组备用 1-2 个 | 把磁铁靠近 / 离开变成输入状态 |
| 磁铁 | 每组 1 个，教师备用 2-4 个 | 模拟门与门框的接近关系 |
| LED | 每组 1 个，每 5 组备用 2-3 个 | 显示当前门状态反馈 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每 5 组备用 1-2 个 | LED 限流 |
| Breadboard 和跳线 | 每组 1 套，每班备用 10-20 根跳线 | 固定输入和输出连接 |
| 纸板小门、胶带或夹子 | 每组 1 套 | 稳定模拟门开 / 关位置 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见门位置变化可以让系统状态变化 |
| 固定输入链路确认 | 15 分钟 | 明确干簧管模块、磁铁、GPIO 27 和读数方向 |
| 上传输入状态程序 | 20 分钟 | 用 Serial Monitor 和 LED 看到近 / 远状态 |
| 预测与实验 | 25 分钟 | 移动磁铁并记录门状态输入证据 |
| 建模与调试 | 10 分钟 | 完成磁力输入链路图和分段检查 |
| 总结与小挑战 | 10 分钟 | 用门状态解释二态输入 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`门的开 / 关状态怎样变成系统可以读取的输入？`

门本身不会直接进入 ESP32。我们把磁铁固定在“门”这一侧，把干簧管模块固定在“门框”这一侧。门靠近时，磁铁靠近模块；门打开时，磁铁离开模块。系统读到的是一个输入状态，再把它标记成“门关上”或“门打开”。

### Micro Knowledge（微知识：干簧管模块只回答近和远）

干簧管模块在本节里的作用很小：它帮助系统判断磁铁是不是靠近。它不像摄像头那样看见整扇门，也不会理解“安全”或“报警”。它只把磁铁接近 / 离开变成 ESP32 能读取的电信号。本节只使用这个二态输入，不展开干簧管内部结构、磁场原理或真实门磁产品设计。

本节不展开：干簧管物理结构、霍尔传感器原理、真实安防系统、多传感器报警、门锁机构或无线通知。

### Task 1（任务一：认识门状态输入链路）

本节固定连接：

```text
Reed Switch Module Signal / DO → ESP32 GPIO 27
Reed Switch Module VCC → ESP32 3V3
Reed Switch Module GND → ESP32 GND
```

LED 固定连接：

```text
ESP32 GPIO 23 → 220Ω/330Ω Resistor → LED → GND
```

合起来是：

```text
Door Position → Magnet Near/Away → Reed Switch Input → LED State Feedback
```

接线和改线前先断开 USB。教师确认 VCC、GND、Signal / DO、LED 方向和电阻位置后，再连接 USB。

### Input / Output Checklist（输入 / 输出检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开；教师确认后再连接 USB |
| 使用干簧管模块，不和霍尔模块同节比较 |
| 模块 `VCC` 接 ESP32 3V3，`GND` 接 GND |
| 模块 `Signal / DO` 接 GPIO 27 |
| 教师已说明磁铁靠近时串口应显示 `LOW` 还是 `HIGH` |
| GPIO 23 接电阻，电阻接 LED 正极，LED 负极接 GND |
| 程序中的 `doorInputPin` 是 27，`stateLedPin` 是 23 |
| 本节只移动磁铁 / 模拟门，不新增报警规则、状态保持或无线通知 |

### Task 2（任务二：上传门状态输入程序）

教师课前根据本班模块确认这一行：

```cpp
const int magnetNearReading = LOW;
```

如果本班干簧管模块在磁铁靠近时读到 `HIGH`，教师把它改成 `HIGH` 后再发给学生。课堂里学生不比较不同模块的读数方向。

```cpp
const int doorInputPin = 27;
const int stateLedPin = 23;

// 教师课前确认：磁铁靠近干簧管模块时读到 LOW 还是 HIGH。
const int magnetNearReading = LOW;

void setup() {
  Serial.begin(9600);
  pinMode(doorInputPin, INPUT_PULLUP);
  pinMode(stateLedPin, OUTPUT);
}

void loop() {
  int inputState = digitalRead(doorInputPin);
  bool magnetNear = (inputState == magnetNearReading);
  bool doorClosed = magnetNear;  // 本节约定：磁铁靠近 = 门关上

  if (doorClosed) {
    digitalWrite(stateLedPin, HIGH);
  } else {
    digitalWrite(stateLedPin, LOW);
  }

  Serial.print("raw=");
  if (inputState == LOW) {
    Serial.print("LOW");
  } else {
    Serial.print("HIGH");
  }

  Serial.print(" magnet=");
  if (magnetNear) {
    Serial.print("NEAR");
  } else {
    Serial.print("AWAY");
  }

  Serial.print(" door=");
  if (doorClosed) {
    Serial.print("CLOSED");
  } else {
    Serial.print("OPEN");
  }

  Serial.print(" led=");
  if (doorClosed) {
    Serial.println("ON");
  } else {
    Serial.println("OFF");
  }

  delay(300);
}
```

上传后打开 Serial Monitor，确认速率是 `9600`。先不要快速移动磁铁，先让它保持靠近 2 秒，再保持离开 2 秒，观察串口文字和外接 LED。

### Task 3（任务三：先预测，再移动磁铁）

每次移动前先写预测。移动后保持 2-3 秒，再记录串口证据。

| 模拟门状态 | 磁铁位置 | 我预测 `raw=` | 我预测 `door=` | 我预测 LED | 实际串口 / LED 证据 |
| --- | --- | --- | --- | --- | --- |
| 门关上 | 靠近模块 |  |  | 亮 / 灭 |  |
| 门打开 | 离开模块 |  |  | 亮 / 灭 |  |
| 门再次关上 | 靠近模块 |  |  | 亮 / 灭 |  |

本节默认只记录靠近和离开两种稳定状态。边界附近的跳动不进入默认记录表；如果教师演示，它只作为“输入设备有有效距离边界”的观察，不做滤波、保持或报警规则。

### Task 4（任务四：写出本班固定状态约定）

根据教师预检查和你的实验结果，完成下面三句话：

```text
本班干簧管模块在磁铁靠近时，ESP32 通常读到：____。
本节把磁铁靠近解释成门状态：____。
本节把磁铁离开解释成门状态：____。
```

再补全输入状态表：

| 磁铁位置 | ESP32 读数 | 门状态标签 | LED 状态反馈 |
| --- | --- | --- | --- |
| 靠近模块 |  |  |  |
| 离开模块 |  |  |  |

这里的 LED 只是在帮助我们看见状态，不表示真实报警已经发生。

### Optional Teacher Demo（可选教师演示：边界附近可能不稳定）

如果课堂时间允许，教师可以把磁铁慢慢移动到模块有效距离边界附近，让学生观察 `raw=`、`magnet=` 或 LED 可能跳变。这个演示只说明输入设备有有效距离边界，不作为默认学生实验或评估要求。

演示边界：

- 只由教师操作或在教师确认距离后操作。
- 不把边界跳变解释成产品报警或安全判断。
- 不要求学生设计滤波、状态保持、解除动作或报警规则。
- 默认记录仍只要求“靠近模块”和“离开模块”两种稳定状态。

### Optional Teacher Demo（可选教师演示：声音也可以是反馈）

如果课堂时间允许，教师可以用一套已经检查过的演示电路短暂展示：同一个门状态输入，也可以让蜂鸣器短响一次。这个演示只回答一个问题：输出形式可以从 LED 换成声音，但输入链路不变。

演示边界：

- 只使用教师课前确认的 3.3V 兼容、低电流有源蜂鸣器模块。
- 只短响、低音量，不持续鸣叫，不让学生贴近耳朵测试。
- 不让学生自行接线、改供电、改成报警器或把蜂鸣器加入评估要求。
- 不把本节扩展成真实门禁、安防产品或多级报警系统。

### Model（建模）

请画出本节输入链路：

```text
Door Position
  ↓
Magnet Near/Away
  ↓
Reed Switch Module
  ↓
ESP32 GPIO 27 Input Reading
  ↓
LED State Feedback
```

再补全表格：

| 系统部分 | 本节具体对象 | 作用 |
| --- | --- | --- |
| Real World State | 门关上 / 门打开 |  |
| Input Trigger | 磁铁靠近 / 离开 |  |
| Input Device | 干簧管模块 |  |
| Program Evidence | Serial Monitor 的 `raw=`、`magnet=`、`door=` |  |
| State Feedback | 外接 LED |  |

用自己的话写一句：

```text
门状态进入系统，不是因为 ESP32 看见门，而是因为 ________。
```

### Debug（调试）

如果 LED 或串口状态不符合预测，不直接说“传感器坏了”。按下面顺序检查：

```text
门 / 磁铁位置 → 模块信号 → ESP32 读数 → 门状态标签 → LED 反馈
```

| 检查点 | 看什么 |
| --- | --- |
| 门 / 磁铁位置 | 磁铁是否真的靠近模块，方向和距离是否在教师标记范围内 |
| 模块连接 | `VCC`、`GND`、`Signal / DO` 是否接到教师指定位置 |
| ESP32 读数 | Serial Monitor 的 `raw=` 是否在靠近 / 离开时变化 |
| 读数方向 | `magnetNearReading` 是否和本班模块预检查方向一致 |
| 门状态标签 | `magnet=NEAR/AWAY` 和 `door=CLOSED/OPEN` 是否符合本节约定 |
| LED 反馈 | GPIO 23、电阻、LED 方向和 GND 是否正确 |

改接线前先断开 USB。接好后请教师确认，再重新连接 USB。不要同时换传感器、换引脚和改代码。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 看完教师边界演示后，用一句话解释为什么“门只开一半”不适合作为本节稳定状态。
2. 让同伴只看 Serial Monitor 的 `magnet=` 和 `door=`，判断模拟门当前是打开还是关上。
3. 重新给 LED 约定意义：LED 亮表示门打开还是门关上？先预测，再说明需要改哪一行规则。

挑战只围绕二态输入和状态反馈，不新增第二个传感器、蜂鸣器学生实验、状态保持、无线通知、网页界面或 Raspberry Pi。

### Hall Module as Future Extension or Fallback（霍尔模块作为后续扩展或备用）

如果干簧管模块不可用，教师可以在课前改用已经验证的 3144 霍尔传感器模块作为备用路径。课堂仍只保留一个默认输入设备，一样记录磁铁靠近 / 离开和 ESP32 读数。

不要在本节同时比较干簧管和霍尔模块。比较两种传感器属于后续扩展或 Hardware / Experiment Review 之后的单独设计，不进入本节 90 分钟主线。

### Summary（总结）

请用自己的话完成三句话：

- 本节的现实世界状态是：____。
- 系统真正读取到的是：____。
- LED 在本节里的作用是：____。

最后再看一遍本节模型：

```text
Door Position → Magnet Near/Away → Reed Switch Input → LED State Feedback
```

今天不是为了做完整报警器，也不是为了做真实安防产品。今天只看见一个系统集成的第一步：门和磁铁的近 / 远关系，可以变成系统可读的输入状态。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出干簧管模块是输入设备，LED 是状态反馈输出。
- 学生能区分门状态、磁铁近 / 远、ESP32 `HIGH` / `LOW` 读数。
- 学生能在移动磁铁前预测串口标签和 LED 状态。
- 学生能完成靠近和离开两类稳定状态记录。
- 学生能画出 `Door Position → Magnet Near/Away → Reed Switch Input → LED State Feedback`。
- 学生能说明本节不是完整报警产品，LED 只帮助观察输入状态。

## What Not To Teach（不教学内容）

本节不讲：

- 真实安防系统、门锁机构、门禁产品或家庭安全部署。
- 状态保持、解除动作、多级报警或多传感器融合。
- 蜂鸣器学生实验、持续响铃、音量设计或声音频率控制。
- 干簧管内部物理结构、霍尔效应原理或两种传感器对比。
- 无线通知、网页界面、手机推送、云服务或数据库。
- 课堂 PC 作为学生建模对象、Raspberry Pi、机器学习或复杂 UI。
