# J2-EX-M2-L1 Distance Reading Becomes a Position Clue（距离读数变成位置线索）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 核心问题 | 同伴只看距离读数，能不能猜出物体在近处、中间还是远处 |
| 默认时长 | 90 分钟 |
| 唯一主要新变量 | 距离读数是否足以作为位置线索 |
| 主要产出 | 位置线索记录表、同伴猜测记录、距离输入证据图 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |

本节是 `J2-EX-M2 Distance Radar` 的第一节探索课。这里的“雷达”是课堂证据游戏：学生移动纸板或书本，ESP32 只显示距离读数；同伴只看读数猜物体位置。程序不输出 `NEAR / MIDDLE / FAR`，不做阈值判断，不进入 J3 Transform。

## Experiment Setup and Preconfiguration（实验配置与预配置）

### Teaching Goals（教学目标）

完成本节后，学生应能：

1. 指出物体位置是真实世界变化，测距模块是输入设备。
2. 区分物体真实位置、距离读数和同伴猜测。
3. 在移动物体前，预测读数会怎样变化。
4. 用表格表达 `Object Position → Distance Reading → Position Clue`。
5. 当同伴猜错时，检查读数是否稳定、位置是否清楚、物体是否对准传感器。

### Pre-class Prep and Fallback（课前准备与备用方案）

- 复用 J2-M3 的 ESP32 + HC-SR04 固定测距配置。
- 教师课前确认 Trig、Echo、供电、GND 和 Serial Monitor 可用。
- Echo 必须经教师预制分压或电平转换后接入 ESP32 GPIO 19；学生不绕过教师预制接口。
- 教师课前在桌面标出 3 个物理位置：近处约 10-15 cm，中间约 30 cm，远处约 50-80 cm。
- 准备一块纸板、书本或盒子作为统一测试物体，正面对准传感器。
- 准备遮挡板或文件夹，让猜测同伴看不到真实物体位置，只能看 Serial Monitor 的读数。
- 准备备用 HC-SR04 或课堂统一等价模块、跳线、USB 数据线和 1-2 块备用 ESP32。

本节默认只用 Serial Monitor 作为反馈。蜂鸣器只可作为教师可选演示，不进入学生默认实验。

### Fixed Experiment Setup（固定实验配置）

| 项目 | 固定选择 |
| --- | --- |
| 开发板 | ESP32 DevKit 或课堂统一 ESP32 开发板 |
| 供电 | USB 给 ESP32 供电；HC-SR04 默认 `VCC → 教师预制 / 确认的 5V`，若使用 3.3V 等价测距模块必须由教师课前确认 |
| 输入设备 | HC-SR04 或课堂统一等价超声波测距模块 |
| Trig 引脚 | GPIO 5 |
| Echo 引脚 | Echo → 教师预制分压 / 电平转换 → GPIO 19 |
| 连接方式 | `VCC → 教师预制 / 确认的 5V`，`GND → ESP32 GND`，`Trig → GPIO 5`，`Echo → 教师预制分压/转换 → GPIO 19` |
| 观察证据 | Arduino IDE Serial Monitor，固定 `9600` |
| 默认反馈 | Serial Monitor 中的距离数字或 `NO_READING` |
| 学生边界 | 移动物体、记录读数、让同伴猜位置；不改 Echo 电平处理、不外接电源、不写阈值程序 |

HC-SR04 如果按 5V 供电，Echo 可能输出 5V。ESP32 GPIO 不按 5V tolerant 处理，所以 Echo 电平处理必须由教师课前完成并验收。

### Parts and Fallback（器材与备用方案）

| 器材 | 数量 | 用途 |
| --- | --- | --- |
| ESP32 DevKit 或课堂统一 ESP32 开发板 | 每组 1 块，教师备用 1-2 块 | 读取距离输入 |
| HC-SR04 或等价测距模块 | 每组 1 个，每 5 组备用 1-2 个 | 距离输入设备 |
| 教师预制 Echo 电平处理接口 | 每组 1 套 | 保护 ESP32 GPIO |
| USB 数据线 | 每组 1 根，每 5 组备用 1-2 根 | 供电、上传、串口观察 |
| Breadboard 和跳线 | 每组 1 套 | 固定输入链路 |
| 纸板、书本或盒子 | 每组 1 个 | 统一测试物体 |
| 近 / 中 / 远位置标记 | 每组 3 个 | 稳定实验位置 |
| 遮挡板或文件夹 | 每组 1 个 | 让同伴只看读数猜位置 |

### Classroom Structure（课堂结构）

| 阶段 | 时间 | 目的 |
| --- | --- | --- |
| 现象引入 | 10 分钟 | 看见距离变化会改变读数 |
| 固定输入链路确认 | 15 分钟 | 明确 Trig、Echo、电平处理和物体摆放 |
| 预测读数线索 | 15 分钟 | 先判断哪些读数可能代表近 / 中 / 远 |
| 盲猜记录实验 | 30 分钟 | 同伴只看读数猜物体位置 |
| 建模与调试 | 10 分钟 | 完成距离输入证据图 |
| 总结与小挑战 | 10 分钟 | 解释读数怎样成为位置线索 |

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`同伴只看距离读数，能不能猜出物体在近处、中间还是远处？`

系统不会直接说“近处”或“远处”。它只显示距离读数。人根据记录和现场线索猜测物体大概在哪里。

```text
Object Position → Distance Reading → Position Clue → Peer Guess
```

### Micro Knowledge（微知识：线索不是判断规则）

本节里的近处、中间、远处是教师贴在桌面上的物理位置标签，不是程序输出的结果。程序只打印距离数字。我们要观察的是：这个数字能不能作为同伴猜位置的线索。

本节不展开：阈值判断、机器人避障、舵机扫描雷达、滤波算法、超声波物理原理。

### Task 1（任务一：确认固定距离输入链路）

本节固定连接：

```text
Distance Sensor Trig → ESP32 GPIO 5
Distance Sensor Echo → teacher level handling → ESP32 GPIO 19
Distance Sensor VCC → teacher-confirmed 5V, or teacher-confirmed 3.3V equivalent module
Distance Sensor GND → ESP32 GND
```

检查表：

| 检查项 | 是 / 否 |
| --- | --- |
| 接线前 USB 已断开；教师确认后再连接 USB |
| HC-SR04 `VCC` 接教师预制 / 确认的 5V，或使用教师确认的 3.3V 等价测距模块 |
| 测距模块 `GND` 接 ESP32 GND |
| Trig 接 GPIO 5 |
| Echo 经过教师预制分压 / 电平转换后接 GPIO 19 |
| 没有把 Echo 直接接到 ESP32 GPIO |
| 传感器正面对准纸板、书本或盒子 |
| Serial Monitor 速率是 `9600` |
| 本节不接舵机、小车、蜂鸣器或外部电源 |

### Task 2（任务二：上传只显示读数的程序）

```cpp
const int trigPin = 5;
const int echoPin = 19;

void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
}

void loop() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH, 30000);

  if (duration == 0) {
    Serial.println("distance=NO_READING");
  } else {
    int distanceCm = duration / 58;
    Serial.print("distance=");
    Serial.print(distanceCm);
    Serial.println("cm");
  }

  delay(300);
}
```

注意：这段程序不输出 `NEAR / MIDDLE / FAR`。它只给出读数证据。

### Task 3（任务三：先建立自己的线索卡）

把物体放到三个教师标记位置，各记录 3 个读数。

| 物理位置 | 我预测读数会怎样 | 连续 3 个读数或 `NO_READING` | 我写给自己的线索 |
| --- | --- | --- | --- |
| 近处，约 10-15 cm |  |  |  |
| 中间，约 30 cm |  |  |  |
| 远处，约 50-80 cm |  |  |  |

如果出现 `NO_READING`，它表示本次没有可信距离读数，不等于某个厘米数字。

### Task 4（任务四：同伴只看读数猜位置）

一名同学移动物体，另一名同学只能看 Serial Monitor，不看物体位置。每轮保持物体 2 秒，记录同伴猜测。

| 轮次 | 实际物理位置 | 串口读数证据 | 同伴猜测 | 是否猜对 | 如果猜错，先检查 |
| --- | --- | --- | --- | --- | --- |
| 第 1 轮 | 近 / 中 / 远 |  |  | 是 / 否 |  |
| 第 2 轮 | 近 / 中 / 远 |  |  | 是 / 否 |  |
| 第 3 轮 | 近 / 中 / 远 |  |  | 是 / 否 |  |

记录原则：

- 物体不要贴到传感器前。
- 物体不要太斜。
- 不把 `NO_READING` 写成厘米数字。
- 如果三行证据差异很大，先检查物体位置和角度，不急着改程序。

### Model and Revise（建模与修订）

完成本节模型：

```text
Object Position → Distance Sensor → Distance Reading → Peer Guess
```

| 系统部分 | 本节对应内容 |
| --- | --- |
| Object Position |  |
| Input Device |  |
| Distance Reading |  |
| Position Clue |  |
| Peer Guess |  |

如果同伴猜错，先找证据原因：

| 问题 | 修订方式 |
| --- | --- |
| 近 / 中 / 远读数太接近 | 重新摆放教师标记，让三个位置差距更明显 |
| 读数跳动很大 | 固定物体角度，保持 2 秒再记录 |
| 出现 `NO_READING` | 检查距离、角度和 Echo / Trig 固定接线 |
| 同伴看到了真实位置 | 用遮挡板挡住物体，只看 Serial Monitor |

再补一句：

```text
距离读数不是位置本身，但它可以成为猜测位置的________。
```

## Assessment Signals（评估信号）

本节通过的信号：

- 学生能说出测距模块提供的是输入读数。
- 学生能区分真实位置、读数证据和同伴猜测。
- 学生能做至少 3 轮同伴只看读数的猜测记录。
- 学生能解释读数为什么能帮助猜位置。
- 学生能说明本节没有让程序做阈值判断，也没有做机器人避障。

## What Not To Teach（不教学内容）

本节不讲：

- 程序阈值判断。
- `NEAR / MIDDLE / FAR` 自动标签。
- 机器人避障。
- 舵机扫描雷达。
- 小车或移动平台。
- 蜂鸣器报警默认路径。
- 滤波、平均值或复杂稳定算法。
