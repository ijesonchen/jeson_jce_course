# J3-M5-L3 Balance Stable and Fast（平衡稳定与快速）

## Lesson Brief（课时简报）

| 项目 | 内容 |
| --- | --- |
| 默认时长 | 90 分钟 |
| 硬件基线 | 见 `../docs/03-Hardware-Kit.md` |
| ESP32 Arduino IDE 入门 | 见 `../docs/04-ESP32-Arduino-IDE-Quickstart.md` |
| 核心问题 | 更稳定的决定为什么可能反应更慢 |
| 唯一主要新变量 | 固定连续 3 次确认带来的稳定 / 迟钝取舍 |
| 主要产出 | 取舍说明、对比日志、稳定性调试图 |

本节不改变确认次数，也不引入新策略。学生只解释同一个 3 次确认规则带来的好处和代价。

## Experiment Setup and Preconfiguration（实验配置与预配置）

- 复用 L2 的程序、接线和阈值。
- 教师准备一段正常对比日志，也可以现场演示。
- 学生只记录和解释，不现场优化算法。

## Classroom Lab Flow（课堂实验流程）

### This Lesson's Question（本节问题）

今天要回答的问题是：`如果稳定规则减少乱跳，为什么系统有时会慢半拍？`

```text
More Stable -> Fewer False Changes
More Stable -> May React Later
```

### Task 1（任务一：看一段对比日志）

```text
raw=2010 direct=ON  onCount=1 offCount=0 stable=OFF
raw=1995 direct=OFF onCount=0 offCount=1 stable=OFF
raw=2022 direct=ON  onCount=1 offCount=0 stable=OFF
raw=2030 direct=ON  onCount=2 offCount=0 stable=OFF
raw=2041 direct=ON  onCount=3 offCount=0 stable=ON
```

| 观察点 | 我看到的证据 | 我的解释 |
| --- | --- | --- |
| 直接判断什么时候变 ON |  |  |
| 稳定判断什么时候变 ON |  |  |
| 哪个更少乱跳 |  |  |
| 哪个反应更慢 |  |  |

### Task 2（任务二：完成取舍表）

| 规则 | 好处 | 代价 | 适合什么情况 |
| --- | --- | --- | --- |
| 直接判断 | 反应快 | 容易被一次跳动影响 | 输入很稳定时 |
| 连续 3 次确认 | 更少乱跳 | 可能慢一点 | 输入靠近阈值时 |

### Task 3（任务三：定位稳定性问题）

```text
输出看起来不对
  ↓
raw 是否在阈值附近跳动？
  ↓
direct 是否跟 raw 一起变化？
  ↓
on/off count 是否连续累计？
  ↓
stable 是否在 3 次确认后才改变？
```

故障卡只处理一处：

| 卡片 | 教师预设问题 | 可见证据 | 学生处理 |
| --- | --- | --- | --- |
| A | 输入一直靠近阈值 | `direct` 来回变 | 说明直接判断不稳定 |
| B | 还没连续 3 次就期待变化 | `onCount` 或 `offCount` 不足 3 | 解释稳定规则正在等待 |
| C | LED 没跟 `stable` 走 | `stable` 改变但 LED 不变 | 定位到输出段，由教师确认接线或输出行 |

### Task 4（任务四：写一句取舍说明）

```text
我会选择连续 3 次确认，因为 ________；我也知道它的代价是 ________。
```

## Assessment Signals（评估信号）

- 学生能说出稳定和反应速度之间的取舍。
- 学生能用 `onCount` / `offCount` 解释为什么稳定决定暂时不变。
- 学生能把问题定位到输入波动、确认计数、稳定决定或输出段。

## What Not To Teach（不教学内容）

本节不改确认次数，不比较算法，不讲滤波、统计、控制理论、复杂数据记录、无线通信、Raspberry Pi 或生产级稳定性。
