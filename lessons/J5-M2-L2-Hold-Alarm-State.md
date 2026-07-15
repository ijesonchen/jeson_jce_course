# J5-M2-L2 Hold Alarm State（保持报警状态）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 输入恢复正常后，报警为什么还可以继续保持 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 报警状态是否被系统记住 |
| 主要产出 | 报警状态图、状态保持观察表、一次解除说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 区分“当前输入异常”和“系统已经进入报警状态”。
2. 解释状态变量可以让系统记住一次已经发生的异常。
3. 在输入恢复正常前，预测报警是否会继续保持。
4. 用状态图表达 `Normal → Trigger → Alarm On → Reset → Normal`。
5. 当报警没有保持或无法解除时，沿输入、触发规则、状态和输出检查。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M2-L1` 的 ESP32 + 按钮 / 开关 + LED 固定配置。
- 教师提前锁定本节异常条件，默认继续使用“按钮按下 / 开关触发侧代表异常”。
- 教师准备一套可工作的“保持报警状态”示例程序，并确认 Serial Monitor 能显示输入、当前异常和报警状态。
- 教师课前确认课堂 ESP32 开发板的复位按键名称和位置，可能标为 `EN`、`RST` 或 `RESET`。
- 本节解除动作固定为先让输入回到正常侧，再由教师确认后按开发板复位，或由教师重新上传程序。学生不自行设计第二个解除按钮。
- 准备备用按钮或开关、LED、电阻、跳线、USB 数据线和 1-2 块备用 ESP32。

本节不新增硬件。蜂鸣器不进入学生实验；若教师展示声音报警，只能短响、低音量、课前确认电流和极性，并由教师控制。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 面包板按钮或教师固定的开关 |
| 输入引脚 | GPIO 27 |
| 输入接法 | GPIO 27 → 按钮 / 开关 → GND，程序使用 `INPUT_PULLUP` |
| 触发条件 | 教师固定，默认 `inputState == LOW` |
| 状态变量 | `alarmOn`，用于记住是否已经触发 |
| 输出设备 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 解除动作 | 输入先回到正常侧，教师确认后按开发板 `EN` / `RST` / `RESET`，或由教师重新上传程序 |
| 观察证据 | 外接 LED 和 Serial Monitor，固定 `9600` |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

复位动作只作为本节固定课堂解除方式，不是学生要设计的新功能。教师不需要讲解 ESP32 启动机制、Bootloader 或芯片复位原理。

### Fixed Release Evidence（固定解除证据）

解除动作必须可观察，不作为“教师魔法”处理。教师按下面顺序操作，学生只记录证据：

| 步骤 | 可见证据 | 学生记录 |
| --- | --- | --- |
| 输入回到正常侧 | Serial Monitor 显示 `abnormalNow=NO`，但 `alarmOn=YES` | 报警保持成立 |
| 教师说明解除动作 | “现在用本节固定 reset 动作让程序重新开始，`alarmOn` 会回到初始值 `false`” | reset 是固定课堂清除动作 |
| 教师按 `EN` / `RST` / `RESET` 或重新上传 | Serial Monitor 重新开始打印，`alarmOn=NO LED=OFF` | 系统回到 Normal |

学生本节不设计第二个解除按钮，也不把 reset 当成报警系统的新输入。它只是为了让课堂能重新回到 Normal 并继续观察状态保持。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 按钮 / 开关 + LED 保持报警系统 | 1 套 | 课前验证和课堂演示 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 运行报警状态程序 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| Breadboard | 每组 1 块 | 固定输入和输出连接 |
| 按钮 / 开关 | 每组 1 个，教师备用 2-4 个 | 产生异常输入 |
| LED | 每组 1 个，每 5 组备用 2-3 个 | 显示报警状态 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每 5 组备用 1-2 个 | LED 限流 |
| 跳线 | 每组 4-8 根，每班备用 10-20 根 | 连接输入、输出和 GND |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复现 L1 报警条件 | 10 分钟 | 确认输入、异常条件和 LED 输出仍可用 |
| 引入保持问题 | 10 分钟 | 区分瞬时反馈和保持状态 |
| 上传保持报警程序 | 20 分钟 | 看见 `alarmOn` 记住触发事件 |
| 预测与观察 | 25 分钟 | 记录输入恢复后报警是否继续 |
| 状态图建模与调试 | 15 分钟 | 完成报警状态图和分段检查 |
| 总结与小挑战 | 10 分钟 | 解释为什么报警需要保持 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`输入恢复正常后，报警为什么还可以继续保持？`

上一节中，LED 只表示当前输入是不是异常。按钮松开后，LED 立刻关闭。很多报警系统不应该这样：一次异常发生后，即使输入恢复正常，也需要继续提醒人，直到有人确认并解除。

### Micro Knowledge（微知识：状态是系统的临时记忆）

状态像程序运行时的一张临时便签。输入异常出现的那一刻，系统可以在便签上写下“报警已经发生”。之后即使输入恢复正常，便签还在，系统就继续保持报警输出。本节只用一个状态变量 `alarmOn`，不展开完整状态机理论。

本节不展开：复杂状态机、按钮去抖、计时器、密码解除、真实安防流程或可靠性工程。

### Task 1（任务一：确认本节固定触发条件）

本节沿用 L1 的固定输入输出链路：

```text
Button / Switch → GPIO 27 → Alarm Condition → LED on GPIO 23
```

教师先确认本节固定异常条件。默认写法是：

```cpp
bool abnormalNow = (inputState == LOW);
```

本节不再改变异常条件。唯一要观察的新变量是：系统有没有用状态记住已经触发过报警。

### Fixed System Checklist（固定系统检查表）

| 检查项 | 是 / 否 |
| --- | --- |
| 按钮 / 开关仍接 GPIO 27 和 GND |
| 外接 LED 仍接 GPIO 23、电阻和 GND |
| 教师已锁定本节异常条件 |
| 本节不改变 `abnormalNow` 那一行 |
| 本节新增的主要对象是 `alarmOn` 状态变量 |
| 教师已说明本组开发板的复位按键位置，或说明由教师重新上传解除 |
| 本节不加第二个按钮、蜂鸣器、传感器、无线通信或 Raspberry Pi |

### Task 2（任务二：上传保持报警程序）

重点看三行：

```cpp
bool alarmOn = false;
if (abnormalNow) {
  alarmOn = true;
}
```

`alarmOn` 一开始是 `false`，表示系统处于正常状态。一旦 `abnormalNow` 成立，程序把 `alarmOn` 改成 `true`。后面没有自动把它改回 `false`，所以报警会保持。

```cpp
const int alarmInputPin = 27;
const int alarmLedPin = 23;

bool alarmOn = false;

void setup() {
  Serial.begin(9600);
  pinMode(alarmInputPin, INPUT_PULLUP);
  pinMode(alarmLedPin, OUTPUT);
}

void loop() {
  int inputState = digitalRead(alarmInputPin);
  bool abnormalNow = (inputState == LOW);  // 本节固定：按下代表异常

  if (abnormalNow) {
    alarmOn = true;
  }

  if (alarmOn) {
    digitalWrite(alarmLedPin, HIGH);
  } else {
    digitalWrite(alarmLedPin, LOW);
  }

  Serial.print("input=");
  if (inputState == LOW) {
    Serial.print("PRESSED");
  } else {
    Serial.print("RELEASED");
  }

  Serial.print(" abnormalNow=");
  if (abnormalNow) {
    Serial.print("YES");
  } else {
    Serial.print("NO");
  }

  Serial.print(" alarmOn=");
  if (alarmOn) {
    Serial.println("YES LED=ON");
  } else {
    Serial.println("NO LED=OFF");
  }

  delay(300);
}
```

上传后打开 Serial Monitor，确认速率是 `9600`。先不要按复位键，先观察状态怎样变化。

### Task 3（任务三：先预测，再触发）

按下面顺序做实验。每一步都先写预测，再观察 LED 和 Serial Monitor。

| 步骤 | 输入动作 | 我预测 `abnormalNow` | 我预测 `alarmOn` | 我预测 LED | 实际证据 |
| --- | --- | --- | --- | --- | --- |
| 1 | 保持正常 / 松开 | YES / NO | YES / NO | 亮 / 灭 |  |
| 2 | 按下或切到触发侧 | YES / NO | YES / NO | 亮 / 灭 |  |
| 3 | 恢复正常 / 松开 | YES / NO | YES / NO | 亮 / 灭 |  |
| 4 | 输入保持正常，教师确认后复位 | YES / NO | YES / NO | 亮 / 灭 |  |

关键观察在第 3 步：输入已经恢复正常，`abnormalNow` 应该变成 `NO`，但 `alarmOn` 仍然可能是 `YES`。
第 4 步不是新的设计挑战。它只是用教师固定 reset 动作观察程序重新开始后，`alarmOn` 从初始值重新变成 `NO`。

### Task 4（任务四：比较瞬时报警和保持报警）

完成对比表：

| 系统版本 | 输入恢复正常后 LED 怎样 | 系统有没有记住触发事件 | 适合什么情境 |
| --- | --- | --- | --- |
| L1 瞬时报警 |  | 没有 / 有 |  |
| L2 保持报警 |  | 没有 / 有 |  |

想一想：如果一个门被打开过，后来又关上了，系统是否应该提醒人曾经发生过异常？这取决于系统目标，而不是取决于 LED 或按钮本身。

### Model（建模：报警状态图）

请把本节系统画成状态图：

```text
Normal
  ↓ Trigger Condition
Alarm On
  ↓ Teacher-checked Reset
Normal
```

再补上一条重要关系：

```text
Alarm On + Input Returns Normal → Alarm On
```

这句话表示：输入恢复正常，不等于报警状态自动解除。

完成表格：

| 当前状态 | 输入事件 | 下一状态 | LED 反馈 |
| --- | --- | --- | --- |
| Normal | 没有异常 |  |  |
| Normal | 出现异常 |  |  |
| Alarm On | 输入恢复正常 |  |  |
| Alarm On | 输入正常后，教师确认并复位 |  |  |

这里的 Reset 表示“本节固定课堂清除动作”。它帮助我们看见状态可以回到 Normal，但不要求学生设计用户解除流程。

### Debug（调试）

如果报警没有按预期保持或解除，按下面顺序检查：

```text
输入状态 → 触发规则 → 状态变量 → LED 输出 → 解除动作
```

| 检查点 | 看什么 |
| --- | --- |
| 输入状态 | Serial Monitor 的 `input=` 是否随按钮 / 开关变化 |
| 触发规则 | `abnormalNow` 是否在触发状态下显示 `YES` |
| 状态变量 | 触发后 `alarmOn` 是否从 `NO` 变成 `YES` |
| LED 输出 | `alarmOn=YES` 时外接 LED 是否亮 |
| 解除动作 | 输入是否先回到正常侧，教师确认的 `EN` / `RST` / `RESET` 或重新上传是否真的让程序重新开始 |

如果松开按钮后 LED 立刻关闭，先检查是否仍在运行 L1 的瞬时报警程序，或代码里是否缺少 `alarmOn = true;` 这一步。不要通过临时改异常条件来掩盖状态问题。

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 向同伴解释：为什么输入恢复正常后，报警还可以保持。
2. 只看 Serial Monitor 中的 `abnormalNow` 和 `alarmOn`，判断系统处于 Normal 还是 Alarm On。
3. 设计一个生活例子，说明“曾经发生过异常”为什么和“现在输入正常”不是同一件事。

挑战只解释状态保持，不新增第二个输入、蜂鸣器、屏幕、无线通知、网页界面或 Raspberry Pi。

### Summary（总结）

请用自己的话完成四句话：

- 本节的异常输入是：____。
- `abnormalNow` 表示：____。
- `alarmOn` 表示：____。
- 输入恢复正常后报警仍保持，是因为：____。

最后再看一遍本节模型：

```text
Input Trigger → Alarm State → LED Feedback → Teacher-checked Reset
```

今天不是为了做更复杂的报警器，而是看见一个系统可以记住已经发生过的异常。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能区分当前异常 `abnormalNow` 和保持状态 `alarmOn`。
- 学生能预测输入恢复正常后 LED 仍可能保持亮起。
- 学生能画出 `Normal → Trigger → Alarm On → Reset → Normal`。
- 学生能说明复位是本节固定解除动作，不是新增系统功能设计。
- 学生遇到异常时能检查输入、触发规则、状态变量、LED 输出和解除动作。

## What Not To Teach（不教学内容）

本节不讲：

- 新异常条件设计；异常条件已经由教师固定。
- 第二个解除按钮、密码解除、计时解除或复杂状态机。
- 蜂鸣器默认实验、长时间响铃、音量设计或声音频率控制。
- 真实安防系统、多传感器融合、可靠性工程。
- ESP32 启动机制、Bootloader、底层复位原理。
- ESP32 无线能力、网页界面、课堂 PC 作为学生建模对象、Raspberry Pi、云服务或手机推送。
