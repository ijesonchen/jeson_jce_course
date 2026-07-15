# J5-EX-M2-L1 One Tilt Event Triggers a Guard（一次倾斜事件触发守护）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 一个倾斜事件怎样触发守护盒状态 / 报警反馈 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 一种事件输入是否触发守护状态 |
| 主要产出 | 倾斜事件记录表、触发规则图、一次预测说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出倾斜传感器是守护盒系统的事件输入设备，LED 是报警反馈输出。
2. 区分真实姿态变化、传感器触发事件、ESP32 读到的 `HIGH` / `LOW`。
3. 在移动传感器前，预测守护状态和 LED 反馈会怎样变化。
4. 记录“安静姿态”和“倾斜触发”两种状态下的串口证据。
5. 画出 `Tilt Event Input → Guard Rule → LED Feedback`。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-EX-M2 Guardian Box` 的最小硬件路径：ESP32 + 倾斜传感器模块 + LED。
- 教师课前确认 Arduino IDE、Board / Port、上传程序和 Serial Monitor 可用。
- 准备一套可工作的 ESP32 + 倾斜传感器模块 + LED 示例系统。
- 教师固定倾斜传感器模块、供电、信号引脚、有效触发姿态和有效电平，并在白板上写清本班固定读数方向：倾斜事件触发时读到 `LOW` 还是 `HIGH`。
- 默认使用教师预搭建或半成品接线；学生只改变传感器姿态，不自行更换传感器、GPIO、供电方式、输出设备或未验证接线。
- 准备备用倾斜传感器模块、LED、电阻、跳线、USB 数据线和 1-2 块备用 ESP32。
- 不准备盒体机械结构、外壳机关、舵机锁扣、外部电源或真实防盗道具。

本节默认只使用 LED 作为报警反馈。蜂鸣器不进入学生实验；如教师需要演示“同一个触发规则也可以换成声音反馈”，只能使用课前确认的 3.3V 兼容、低电流有源蜂鸣器模块，低音量、短响，由教师操作，不让学生自行接线或改成持续报警。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | SW-520D 倾斜传感器模块或课堂统一倾斜模块 |
| 输入引脚 | GPIO 27 |
| 输入接法 | `VCC → 3V3`，`GND → GND`，`Signal / DO → GPIO 27` |
| 有效电平 | 教师课前固定；示例默认倾斜触发时读到 `LOW` |
| 输出设备 | 外接 5mm LED，作为报警反馈 |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 观察证据 | 外接 LED 和 Serial Monitor，固定 `9600` |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

如果课堂倾斜模块标注不是 `Signal / DO`，教师课前统一替换为本班模块上的实际信号端名称。学生不根据线色猜测 VCC、GND 或信号端。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 倾斜传感器模块 + LED 示例系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 读取倾斜事件并运行守护规则 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| 倾斜传感器模块 | 每组 1 个，每 5 组备用 1-2 个 | 把姿态变化变成事件输入 |
| LED | 每组 1 个，每 5 组备用 2-3 个 | 显示当前报警反馈 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每 5 组备用 1-2 个 | LED 限流 |
| Breadboard 和跳线 | 每组 1 套，每班备用 10-20 根跳线 | 固定输入和输出连接 |
| 纸板底座、胶带或夹子 | 每组 1 套 | 固定“安静姿态”和“倾斜触发”两个演示位置 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见传感器姿态变化可以触发守护反馈 |
| 固定输入链路确认 | 15 分钟 | 明确倾斜模块、GPIO 27、GPIO 23 和有效电平 |
| 上传事件触发程序 | 20 分钟 | 用 Serial Monitor 和 LED 看到触发 / 未触发 |
| 预测与实验 | 25 分钟 | 改变姿态并记录守护状态证据 |
| 建模与调试 | 10 分钟 | 完成触发规则图和分段检查 |
| 总结与小挑战 | 10 分钟 | 用一个事件输入解释守护盒 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`一个倾斜事件怎样触发守护盒状态 / 报警反馈？`

守护盒不是因为外壳很复杂才像一个系统。今天只看最小系统：一个倾斜传感器告诉 ESP32 “发生了一个事件”，程序用一条规则判断是否进入报警反馈，LED 把结果显示给人。

### Micro Knowledge（微知识：事件输入只回答是否触发）

倾斜传感器在本节里的作用很小：它不理解“有人偷东西”，也不知道盒子在哪里。它只帮助系统判断当前姿态是否达到教师固定的触发方向。程序把这个读数解释成 `event=TRIGGERED` 或 `event=QUIET`，再决定 LED 是否亮起。

本节不展开：倾斜开关内部结构、震动传感器比较、磁力输入、盒体结构、舵机锁扣、真实防盗系统或无线报警。

### Task 1（任务一：认识事件触发链路）

本节固定连接：

```text
Tilt Sensor Signal / DO → ESP32 GPIO 27
Tilt Sensor VCC → ESP32 3V3
Tilt Sensor GND → ESP32 GND
```

LED 固定连接：

```text
ESP32 GPIO 23 → 220Ω/330Ω Resistor → LED → GND
```

合起来是：

```text
Tilt Event Input → Guard Rule → LED Feedback
```

接线和改线前先断开 USB。教师确认 VCC、GND、Signal / DO、LED 方向和电阻位置后，再重新连接 USB。

### Input / Output Checklist（输入 / 输出检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开；教师确认后再连接 USB |
| 使用倾斜传感器模块，不同时比较震动或磁力输入 |
| 模块 `VCC` 接 ESP32 3V3，`GND` 接 GND |
| 模块 `Signal / DO` 接 GPIO 27 |
| 教师已说明倾斜事件触发时串口应显示 `LOW` 还是 `HIGH` |
| GPIO 23 接电阻，电阻接 LED 正极，LED 负极接 GND |
| 程序中的 `tiltInputPin` 是 27，`guardLedPin` 是 23 |
| 本节只改变传感器姿态，不新增第二传感器、蜂鸣器学生实验、机械机关或无线通知 |

### Task 2（任务二：上传守护触发程序）

教师课前根据本班模块确认这一行：

```cpp
const int tiltEventReading = LOW;
```

如果本班倾斜模块在触发姿态读到 `HIGH`，教师把它改成 `HIGH` 后再发给学生。课堂里学生不比较不同模块的读数方向。

```cpp
const int tiltInputPin = 27;
const int guardLedPin = 23;

// 教师课前确认：倾斜事件触发时读到 LOW 还是 HIGH。
const int tiltEventReading = LOW;

void setup() {
  Serial.begin(9600);
  pinMode(tiltInputPin, INPUT_PULLUP);
  pinMode(guardLedPin, OUTPUT);
}

void loop() {
  int inputState = digitalRead(tiltInputPin);
  bool tiltEvent = (inputState == tiltEventReading);
  bool guardAlertNow = tiltEvent;  // 本节只有一条规则：倾斜事件触发报警反馈

  if (guardAlertNow) {
    digitalWrite(guardLedPin, HIGH);
  } else {
    digitalWrite(guardLedPin, LOW);
  }

  Serial.print("raw=");
  if (inputState == LOW) {
    Serial.print("LOW");
  } else {
    Serial.print("HIGH");
  }

  Serial.print(" event=");
  if (tiltEvent) {
    Serial.print("TRIGGERED");
  } else {
    Serial.print("QUIET");
  }

  Serial.print(" guard=");
  if (guardAlertNow) {
    Serial.print("ALERT");
  } else {
    Serial.print("OK");
  }

  Serial.print(" led=");
  if (guardAlertNow) {
    Serial.println("ON");
  } else {
    Serial.println("OFF");
  }

  delay(300);
}
```

上传后打开 Serial Monitor，确认速率是 `9600`。先不要快速晃动传感器，先让它保持教师标记的安静姿态 2 秒，再保持倾斜触发姿态 2 秒，观察串口文字和外接 LED。

### Task 3（任务三：先预测，再改变姿态）

每次移动前先写预测。移动后保持 2-3 秒，再记录串口证据。

| 传感器姿态 | 我预测 `raw=` | 我预测 `event=` | 我预测 `guard=` | 我预测 LED | 实际串口 / LED 证据 |
| --- | --- | --- | --- | --- | --- |
| 安静姿态 |  |  |  | 亮 / 灭 |  |
| 倾斜触发 |  |  |  | 亮 / 灭 |  |
| 回到安静姿态 |  |  |  | 亮 / 灭 |  |

本节默认只记录两种稳定姿态。轻微晃动、边界角度、快速摇动造成的跳变不进入默认记录表；如果教师演示，它只作为“事件输入需要固定触发条件”的观察，不做滤波、计数、状态保持或多传感器判断。

### Task 4（任务四：写出本班固定触发规则）

根据教师预检查和你的实验结果，完成下面三句话：

```text
本班倾斜传感器在触发姿态时，ESP32 通常读到：____。
本节把这个事件解释成守护状态：____。
本节 LED 亮表示：____。
```

再补全触发规则表：

| 传感器状态 | ESP32 读数 | 事件标签 | 守护状态 | LED 反馈 |
| --- | --- | --- | --- | --- |
| 安静姿态 |  |  |  |  |
| 倾斜触发 |  |  |  |  |

这里的 LED 只是在帮助我们看见报警反馈，不表示真实防盗系统已经完成。

### Optional Teacher Demo（可选教师演示：声音也可以是反馈）

如果课堂时间允许，教师可以用一套已经检查过的演示电路短暂展示：同一个倾斜事件，也可以让蜂鸣器短响一次。这个演示只回答一个问题：反馈形式可以从 LED 换成声音，但输入和规则不变。

演示边界：

- 只使用教师课前确认的 3.3V 兼容、低电流有源蜂鸣器模块。
- 只短响、低音量，不持续鸣叫，不让学生贴近耳朵测试。
- 不让学生自行接线、改供电、改成报警器或把蜂鸣器加入评估要求。
- 不把本节扩展成真实防盗系统、多级报警或完整产品。

### Model（建模）

请画出本节触发链路：

```text
Sensor Posture
  ↓
Tilt Sensor Module
  ↓
ESP32 GPIO 27 Input Reading
  ↓
Guard Rule
  ↓
LED Feedback
```

再补全表格：

| 系统部分 | 本节具体对象 | 作用 |
| --- | --- | --- |
| Real World Event | 传感器安静 / 倾斜 |  |
| Input Device | 倾斜传感器模块 |  |
| Program Evidence | Serial Monitor 的 `raw=`、`event=`、`guard=` |  |
| Rule | `guardAlertNow = tiltEvent` |  |
| Feedback | 外接 LED |  |

用自己的话写一句：

```text
守护盒进入报警反馈，不是因为盒子真的理解危险，而是因为 ________。
```

### Debug（调试）

如果 LED 或串口状态不符合预测，不直接说“传感器坏了”。学生先固定当前姿态，记录串口和 LED 证据，再举手请教师按顺序检查。

```text
传感器姿态 → 模块信号 → ESP32 读数 → 守护规则 → LED 反馈
```

| 检查点 | 学生先看什么 | 教师确认什么 |
| --- | --- | --- |
| 传感器姿态 | 是否保持在教师标记的安静姿态或倾斜触发姿态 | 姿态标签和固定位置是否清楚 |
| ESP32 读数 | Serial Monitor 的 `raw=` 是否在两种姿态下变化 | 模块信号线是否仍接到 GPIO 27 |
| 守护规则 | `event=TRIGGERED/QUIET` 和 `guard=ALERT/OK` 是否符合本节规则 | `tiltEventReading` 是否和本班模块预检查方向一致 |
| LED 反馈 | 串口已经显示 `guard=ALERT` 时，LED 是否亮起 | GPIO 23、电阻、LED 方向和 GND 是否正确 |
| 模块连接 | 只指出自己看到的 `VCC`、`GND`、`Signal / DO` 标签 | 教师断开 USB 后按固定图检查连接 |

学生本节不自行改接线、不换传感器、不换引脚、不改供电，也不修改 `tiltEventReading`。如果教师需要修正硬件或有效电平，一次只处理一段，重新连接 USB 后先复测同一姿态。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 让同伴只看 Serial Monitor 的 `event=` 和 `guard=`，判断传感器当前是否触发。
2. 重新约定 LED 意义：LED 亮表示 `ALERT`，还是 LED 灭表示 `ALERT`？先预测，再说明需要改哪一段输出规则。
3. 看完教师边界演示后，用一句话解释为什么快速摇动不适合作为本节默认记录状态。

挑战只围绕一个倾斜事件和一个反馈，不新增震动输入、磁力输入、第二个传感器、蜂鸣器学生实验、状态保持、外壳机关、无线通知、网页界面或 Raspberry Pi。

### Future Extensions Stay Out of This Lesson（后续扩展不进入本节）

后续可以把震动传感器、磁力传感器、第二个事件输入或蜂鸣器短响作为单独扩展。但本节不比较这些输入，也不让学生设计盒体机关。

如果教师想把“守护盒”做成真实作品展示，应先经过新的 Mission / hardware review，而不是把机械结构、舵机锁扣、外部供电、PC / 网页状态页或无线通知塞回本节。

### Summary（总结）

请用自己的话完成三句话：

- 本节的事件输入是：____。
- 本节的守护规则是：____。
- LED 在本节里的作用是：____。

最后再看一遍本节模型：

```text
Tilt Event Input → Guard Rule → LED Feedback
```

今天不是为了做完整防盗系统，也不是为了做盒体机械结构。今天只看见一个系统集成的最小入口：一种事件输入，可以经过一条规则触发一种反馈。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能指出倾斜传感器是事件输入设备，LED 是报警反馈输出。
- 学生能区分真实姿态、触发事件和 ESP32 `HIGH` / `LOW` 读数。
- 学生能在改变姿态前预测串口标签和 LED 状态。
- 学生能完成安静姿态和倾斜触发两类稳定状态记录。
- 学生能画出 `Tilt Event Input → Guard Rule → LED Feedback`。
- 学生能说明本节不是完整防盗产品，LED 只帮助观察报警反馈。

## What Not To Teach（不教学内容）

本节不讲：

- 真实防盗系统、安防产品、锁具、盒体机械结构、外壳机关或舵机锁扣。
- 震动传感器、磁力传感器、多传感器融合或第二个事件输入。
- 状态保持、解除动作、计数触发、滤波算法或完整状态机。
- 蜂鸣器学生实验、持续响铃、音量设计或声音频率控制。
- 外部供电、大电流负载、继电器、电磁锁或高功率执行器。
- 无线通知、网页状态页、手机推送、云服务或数据库。
- 课堂 PC 作为学生建模对象、Raspberry Pi、机器学习或复杂 UI。
