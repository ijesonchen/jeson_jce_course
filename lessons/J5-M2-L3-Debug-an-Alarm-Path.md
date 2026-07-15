# J5-M2-L3 Debug an Alarm Path（调试报警路径）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 报警行为不对时，怎样沿报警路径定位问题 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 报警故障定位路径 |
| 主要产出 | 报警故障定位图、分段检查记录、一次诊断说明 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 不把“报警没亮”或“报警一直亮”直接判断为硬件坏了。
2. 沿 `输入动作 → 程序读数 → 异常条件 → 报警状态 → LED 输出 → 人的反馈` 分段检查。
3. 区分输入故障、规则故障、状态故障和 LED 输出故障。
4. 每次只检查或修改一个可疑点，并记录证据。
5. 画出一张报警故障定位图，说明自己把问题定位到哪一段。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 `J5-M2-L2` 的 ESP32 + 按钮 / 开关 + LED 保持报警系统。
- 准备 1 套完全可工作的保持报警示例系统。
- 准备 1 张默认学生故障卡：状态更新缺失。每张卡只放一个故障，不把接线错误、程序错误和状态误解混在一起。
- 教师可另备 1 张演示卡：LED 输出链路松动。输入线、规则写反、旧程序版本和模型误解只作为纸面案例或扩展讨论。
- 教师提前确认每张故障卡能在 3-5 分钟内通过 Serial Monitor 和 LED 证据定位。
- 准备备用按钮或开关、LED、电阻、跳线、USB 数据线和 1-2 块备用 ESP32。
- 本节继续使用 USB 给 ESP32 供电，不使用外部电源。

本节默认仍只使用 LED 作为报警反馈。蜂鸣器、无线通知、屏幕、网页界面和 Raspberry Pi 都不进入故障练习；如果教师单独演示声音报警，必须使用短响、低音量、教师预检查的低电流方案，并且不让学生把声音安全问题带入本节排错主线。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电 |
| 输入设备 | 面包板按钮或教师固定的开关 |
| 输入引脚 | GPIO 27 |
| 输入接法 | GPIO 27 → 按钮 / 开关 → GND，程序使用 `INPUT_PULLUP` |
| 触发条件 | 教师固定，默认 `inputState == LOW` |
| 状态变量 | `alarmOn` |
| 输出设备 | 外接 5mm LED |
| 输出引脚 | GPIO 23 |
| LED 接法 | GPIO 23 → 220Ω / 330Ω 电阻 → LED 正极；LED 负极 → GND |
| 解除动作 | 输入先回到正常侧，教师确认后按开发板 `EN` / `RST` / `RESET`，或由教师重新上传程序 |
| 观察证据 | 外接 LED 和 Serial Monitor，固定 `9600` |
| 课堂 PC | 只用于 Arduino IDE 上传和 Serial Monitor 观察，不作为学生建模对象 |

本节不改变硬件组合，不新增第二个按钮，不改变供电方式。

### Suggested Fault Cards（建议故障卡）

每张故障卡只放一个故障。默认学生实操只使用 C：状态更新缺失。E 由教师演示，其他卡只作为纸面案例或扩展讨论。

| 故障卡 | 现象 | 目标定位段 |
| --- | --- | --- |
| C：默认学生卡：状态更新缺失 | `abnormalNow=YES` 出现过，但 `alarmOn` 没有保持为 `YES` | 报警状态 |
| E：教师演示卡：LED 输出链路松动 | Serial Monitor 显示 `alarmOn=YES LED=ON`，但外接 LED 不亮 | LED 输出 |
| A：纸面案例：输入线接错孔位 | 按钮动作后 Serial Monitor 的 `input=` 不按预期变化 | 输入动作 / 程序读数 |
| B：纸面案例：异常条件写反 | 输入读数变化正常，但 `abnormalNow` 在相反状态下显示 `YES` | 异常条件 |
| D：纸面案例：仍在运行 L1 瞬时程序 | 输入恢复正常后 LED 立刻关闭，不符合 L2 保持模型 | 报警状态 / 程序版本 |
| F：纸面案例：把保持当成故障 | 输入恢复正常后 LED 仍亮，学生误以为系统坏了 | 人的反馈 / 模型理解 |

课堂主线只要求学生完整诊断 C。E 用于教师示范“串口状态正确但输出链路异常”。A、B、D、F 只帮助学生迁移定位图，不进入默认实操负担。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| 可工作的 ESP32 + 按钮 / 开关 + LED 保持报警系统 | 1 套 | 课前验证和课堂演示 |
| 单一故障卡或故障练习系统 | 每组 1 张起 | 分段定位训练 |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 运行或验证故障系统 |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| 按钮 / 开关 | 每组 1 个，教师备用 2-4 个 | 产生异常输入 |
| LED | 每组 1 个，每 5 组备用 2-3 个 | 报警反馈输出 |
| 220Ω 或 330Ω 电阻 | 每组 1 个，每 5 组备用 1-2 个 | LED 限流 |
| 跳线 | 每组 4-8 根，每班备用 10-20 根 | 连接输入、输出和 GND |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 复习正常报警路径 | 10 分钟 | 回到输入、规则、状态、输出、反馈模型 |
| 教师示范分段定位 | 15 分钟 | 展示如何用 Serial Monitor 和 LED 证据定位 |
| 学生观察故障现象 | 10 分钟 | 先描述默认故障卡 C 的现象，不急着修 |
| 学生分段排查 | 25 分钟 | 每组处理一个状态故障并记录证据 |
| 教师演示与建模交流 | 20 分钟 | 用 LED 输出演示或纸面案例形成报警故障定位图 |
| 总结与小挑战 | 10 分钟 | 迁移定位方法，不新增器材 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`报警行为不对时，怎样沿报警路径定位问题？`

你可能看到不同现象：按下后 LED 不亮，松开后 LED 还亮，串口说报警了但灯不亮，或者 LED 一直亮。今天不靠猜，也不把所有线拔掉重来。我们沿报警模型一段一段找证据。

### Micro Knowledge（微知识：调试要找证据，不是找替罪对象）

调试不是先猜“哪个零件坏了”，而是沿系统模型缩小范围。报警系统可以拆成输入动作、程序读数、异常条件、报警状态、LED 输出和人的反馈。每一段都有证据：按钮动作、Serial Monitor、状态变量、LED 亮灭和人的解释。证据能帮我们判断问题在哪一段。

本节不展开：完整电子学、按钮去抖、复杂状态机、日志系统或生产级监控。

### Task 1（任务一：画出正常报警路径）

正常保持报警系统应该这样工作：

```text
Input Action
  ↓
Program Reading
  ↓
Alarm Condition
  ↓
Alarm State
  ↓
LED Feedback
  ↓
Human Response / Reset
```

对应到本节实物：

| 报警路径段 | 本节证据 |
| --- | --- |
| Input Action | 按钮 / 开关是否被按下或切到触发侧 |
| Program Reading | Serial Monitor 中的 `input=PRESSED` 或 `input=RELEASED` |
| Alarm Condition | Serial Monitor 中的 `abnormalNow=YES/NO` |
| Alarm State | Serial Monitor 中的 `alarmOn=YES/NO` |
| LED Feedback | 外接 LED 是否亮，串口是否显示 `LED=ON/OFF` |
| Human Response / Reset | 学生是否能说出报警保持是否符合模型，输入正常后教师是否确认复位 |

### Task 2（任务二：使用带证据的保持报警程序）

本节使用和 L2 同一类程序，但保留更清楚的串口证据。学生不需要新增功能，只需要读证据。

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
  bool abnormalNow = (inputState == LOW);  // 教师固定条件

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

如果教师给的是故障代码，不要马上改。先观察它和正常路径相比，哪一段的证据不一致。

### Task 3（任务三：先描述故障现象）

拿到故障卡后，先不要修。观察 1 分钟，记录你看到的证据。

默认学生卡是“状态更新缺失”。如果教师发给你的是演示卡或纸面案例，只记录证据和定位段，不自行拆线或改多个地方。

| 观察项 | 记录 |
| --- | --- |
| 输入动作是什么 |  |
| Serial Monitor 的 `input=` 怎样变化 |  |
| `abnormalNow=` 是否符合触发条件 |  |
| `alarmOn=` 是否在触发后保持 |  |
| 串口写 `LED=ON` 时外接 LED 是否真的亮 |  |
| 我第一眼怀疑哪一段 |  |

只写现象，不写“肯定坏了”。

### Task 4（任务四：按路径分段检查）

按照下面顺序检查。每次只检查或修改一个可疑点，改变前先告诉同伴你准备检查哪一段。

```text
输入动作 → 程序读数 → 异常条件 → 报警状态 → LED 输出 → 人的反馈
```

| 检查段 | 正常证据 | 常见问题 | 我看到的证据 |
| --- | --- | --- | --- |
| 输入动作 | 按钮 / 开关确实改变位置 | 没按稳，开关没有到教师标记侧 |  |
| 程序读数 | `input=` 随输入动作变化 | 接错 GPIO、GND 松动、程序读错引脚 |  |
| 异常条件 | 触发状态时 `abnormalNow=YES` | `LOW` / `HIGH` 条件写反 |  |
| 报警状态 | 触发后 `alarmOn=YES` 并保持 | 没有 `alarmOn = true;`，或仍运行 L1 程序 |  |
| LED 输出 | `LED=ON` 时外接 LED 亮 | GPIO 23、LED 方向、电阻或 GND 出错 |  |
| 人的反馈 | 能说明保持是否符合模型 | 把“保持报警”误判成故障 |  |

安全规则：改接线前先断开 USB。接好后请教师确认，再重新连接 USB。不要同时改接线和代码。

### Task 5（任务五：完成一次诊断记录）

把你真正做过的一次定位过程写下来。

| 步骤 | 我检查哪一段 | 看到什么证据 | 下一步判断 |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |

最后写一句：

```text
这次报警问题最可能发生在 ________ 段，因为 ________。
```

如果你没有完全修好，也要写出已经排除哪些段。例如：`我确认 input 和 abnormalNow 正常，但 LED=ON 时外接 LED 不亮，所以问题更可能在 LED 输出链路。`

### Model（建模：报警故障定位图）

请把今天的定位方法画成图。可以使用下面模板：

```text
报警表现不符合预测
  ↓
先描述现象
  ↓
输入动作是否真的发生？
  ↓
程序读数是否随输入变化？
  ↓
异常条件是否把正确状态判断为异常？
  ↓
报警状态是否被设置并保持？
  ↓
LED 输出是否把状态显示出来？
  ↓
人的解释是否符合保持报警模型？
```

也可以画成表格：

| 系统段 | 我能看到的证据 | 可能故障 |
| --- | --- | --- |
| Input Action |  |  |
| Program Reading |  |  |
| Alarm Condition |  |  |
| Alarm State |  |  |
| LED Feedback |  |  |
| Human Response / Reset |  |  |

### Debug Case（调试案例）

用下面案例练习定位，不一定都要实际接线。

| 现象 | 先看哪段 | 可能解释 |
| --- | --- | --- |
| 按下按钮后，`input=` 没变化 | 程序读数 | 输入线接错、GND 松动或程序读错引脚 |
| `input=PRESSED`，但 `abnormalNow=NO` | 异常条件 | 条件可能写成了 `inputState == HIGH` |
| `abnormalNow=YES` 出现过，但松开后 LED 灭了 | 报警状态 | 可能仍在运行 L1 程序或缺少状态保持 |
| `alarmOn=YES LED=ON`，外接 LED 不亮 | LED 输出 | GPIO 23、电阻、LED 方向或 GND 出错 |
| 松开后 LED 仍亮，学生说坏了 | 人的反馈 / 模型理解 | 这可能正是 L2 的保持报警行为 |

### Challenge（挑战）

按课堂进度选择一个，不要求全部完成。

1. 教师只给你一句现象：`Serial Monitor 显示 alarmOn=YES LED=ON，但外接 LED 不亮。` 你判断应该先检查哪一段。
2. 同伴说：`松开按钮后 LED 还亮，所以程序错了。` 你用状态图解释为什么这可能不是故障。
3. 把报警故障定位图改写成一句口令：`先看____，再查____，然后确认____。`

挑战只迁移调试方法，不新增传感器、蜂鸣器、舵机、屏幕、无线通知、网页界面或 Raspberry Pi。

### Summary（总结）

请用自己的话完成四句话：

- 报警路径可以拆成：____。
- Serial Monitor 能帮助我们看到：____。
- 如果串口显示报警但 LED 不亮，我会先检查：____。
- 如果输入恢复正常后报警保持，我需要先判断它是：____。

最后再看一遍本节模型：

```text
Input Action → Program Reading → Alarm Condition → Alarm State → LED Feedback → Human Response
```

今天不是为了制造更多故障，而是学会沿模型定位报警系统哪里没有按预期工作。

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能画出报警故障定位路径。
- 学生能用 Serial Monitor 区分输入读数、异常条件和报警状态。
- 学生能判断 `alarmOn=YES LED=ON` 但外接 LED 不亮时，问题更可能在输出链路。
- 学生能说明输入恢复后报警保持不一定是故障。
- 学生每次只检查或修改一个可疑点，并记录证据。

## What Not To Teach（不教学内容）

本节不讲：

- 新硬件、新报警输出或第二个输入。
- 蜂鸣器默认接线、长时间响铃、音量设计或声音频率控制。
- 多传感器融合、真实安防系统、可靠性工程或生产监控。
- 无线通知、网页界面、手机推送、云服务或数据库。
- 课堂 PC 作为学生建模对象、Raspberry Pi、机器学习或复杂 UI。
