# J4-M3 Teacher Artifact: ESP-NOW Log Contract（教师材料：ESP-NOW 日志契约）

This teacher artifact fixes the runnable default path for `J4-M3 Wireless Signal`. It is teacher-facing. Students should see the Serial Monitor evidence and the small editable message line, not the wireless setup code.

## Selected Implementation（选定实现）

| Item | Fixed Choice |
| --- | --- |
| Wireless implementation | ESP-NOW local classroom pair |
| Devices | One ESP32 Sender and one ESP32 Receiver |
| Classroom pairing | Teacher assigns one `pairId` per group, for example `PAIR01` |
| Sender sketch | `references/teacher-artifacts/j4-m3-esp-now-sender/j4-m3-esp-now-sender.ino` |
| Receiver sketch | `references/teacher-artifacts/j4-m3-esp-now-receiver/j4-m3-esp-now-receiver.ino` |
| Message cadence | Sender attempts one message every 1000 ms |
| Message id | `seq` starts at 1 and increases by 1 for each send attempt |
| Student editable values | L2: `messageText`, for example `STATE:ON` or `STATE:OFF`; L3 fault card A: `sendEnabled` |
| Student non-editable values | ESP-NOW setup, broadcast peer handling, pair id, cadence, wireless configuration |

The default teacher sketches use ESP-NOW broadcast filtered by `pairId`. This avoids classroom-time MAC address copying while keeping the student-facing model as one labeled Sender and one labeled Receiver. Both logs must show the same `seq` for the same message round.

## Required Sender Log（必需发送端日志）

The Sender sketch prints one group of evidence per send attempt:

```text
ROLE:SENDER pair=PAIR01
CONNECTION:READY seq=1
SENT:seq=1 STATE:ON
```

If the teacher intentionally changes `simulateConnectionNotReady` to `true` in the Sender sketch, the Sender prints:

```text
ROLE:SENDER pair=PAIR01
CONNECTION:NOT_READY seq=1
SENT:SKIPPED seq=1 STATE:ON
```

`CONNECTION:READY` means the teacher-verified local wireless example is in the normal classroom state for this pair. It is not a guarantee of internet access, router access, cloud access, or production reliability.

## Required Receiver Log（必需接收端日志）

The Receiver sketch prints each accepted message:

```text
ROLE:RECEIVER pair=PAIR01
RECEIVED:seq=1 STATE:ON
INTERPRET:seq=1 STATE_IS_ON
```

For `STATE:OFF`, the fixed interpretation is:

```text
RECEIVED:seq=2 STATE:OFF
INTERPRET:seq=2 STATE_IS_OFF
```

For a teacher demo message such as `STATUS:ON`, the Receiver may print:

```text
RECEIVED:seq=3 STATUS:ON
INTERPRET:seq=3 NO_MATCH
```

## Teacher Setup Steps（教师设置步骤）

1. Open `references/teacher-artifacts/j4-m3-esp-now-receiver/j4-m3-esp-now-receiver.ino`.
2. Confirm `pairId` is the group pair id, for example `PAIR01`, then upload it to the board labeled `Receiver`.
3. Open `references/teacher-artifacts/j4-m3-esp-now-sender/j4-m3-esp-now-sender.ino`.
4. Confirm the same `pairId`, confirm `simulateConnectionNotReady = false`, and upload it to the board labeled `Sender`.
5. Open Serial Monitor at `9600` for both boards, or prepare a verified two-log sample if only one monitor can be shown at a time.
6. Verify at least three matching rounds before class:

```text
Sender:   CONNECTION:READY seq=1
Sender:   SENT:seq=1 STATE:ON
Receiver: RECEIVED:seq=1 STATE:ON
Receiver: INTERPRET:seq=1 STATE_IS_ON
```

7. Keep one known-good pair or a known-good log sample for recovery.

## Recovery Steps（恢复步骤）

Use this order during class:

1. Check labels: `Sender`, `Receiver`, `Sender Log`, `Receiver Log`.
2. Check USB power and Serial Monitor speed `9600`.
3. Check whether `seq` is increasing on the Sender.
4. Check whether the Receiver shows the same `seq`.
5. If `CONNECTION:NOT_READY` appears, confirm `simulateConnectionNotReady = false`, re-upload the normal Sender sketch, or use the backup pair. Students record the evidence but do not modify wireless setup.
6. If the wireless environment is unreliable, switch to the verified two-log sample and continue the model lesson.

## Student Boundary（学生边界）

Students may change only the variable named by the current Lesson task.

For L2 message-content work:

```cpp
String messageText = "STATE:ON";
```

For L3 fault card A:

```cpp
bool sendEnabled = true;
```

Students do not choose wireless protocol, configure Wi-Fi, enter passwords, change ESP-NOW setup, edit pair ids, add devices, use a router, use cloud services, or troubleshoot production networking.
