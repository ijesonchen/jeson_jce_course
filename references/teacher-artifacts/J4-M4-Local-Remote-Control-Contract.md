# J4-M4 Teacher Artifact: Local Remote Control Contract（教师材料：本地远程控制契约）

This teacher-facing artifact fixes the default runnable path for `J4-M4 Simple Remote Control`. Students should see one prepared browser button, Serial Monitor evidence, and local LED output. Students do not edit Wi-Fi setup, web page code, addresses, accounts, cloud services, or security settings.

## Selected Implementation（选定实现）

| Item | Fixed Choice |
| --- | --- |
| Remote entry | Teacher-preconfigured local browser button page |
| Local device | One ESP32 running the prepared receiver / output sketch |
| Output | GPIO 23 LED or a teacher-verified safe board output |
| Serial speed | `9600` |
| Student editable values | None in L1; L2 may change only a teacher-named interpretation label if the teacher provides that variant |
| Student non-editable values | Wi-Fi setup, local page HTML, server routes, AP name, password, browser address, output pin |

## Required Log Contract（必需日志契约）

A valid ON action prints one group of evidence:

```text
REMOTE_ACTION:seq=1 BUTTON=ON
CONTROL:seq=1 LED:ON
LOCAL_RECEIVE:seq=1 LED:ON
INTERPRET:seq=1 KNOWN_CONTROL
LOCAL_OUTPUT:seq=1 LED=ON
```

A valid OFF action prints:

```text
REMOTE_ACTION:seq=2 BUTTON=OFF
CONTROL:seq=2 LED:OFF
LOCAL_RECEIVE:seq=2 LED:OFF
INTERPRET:seq=2 KNOWN_CONTROL
LOCAL_OUTPUT:seq=2 LED=OFF
```

An unknown teacher demo command may print. The teacher can trigger it by opening `/teacher/blink-demo`; the route is not linked from the student page.

```text
REMOTE_ACTION:seq=3 BUTTON=BLINK
CONTROL:seq=3 LED:BLINK
LOCAL_RECEIVE:seq=3 LED:BLINK
INTERPRET:seq=3 NO_MATCH
LOCAL_OUTPUT:seq=3 LED=UNCHANGED
```

## Teacher Setup Steps（教师设置步骤）

1. Open `references/teacher-artifacts/j4-m4-local-remote-control/j4-m4-local-remote-control.ino`.
2. Replace the placeholder AP name and password with classroom-safe values before class.
3. Upload the sketch to the ESP32 labeled `Local Receiver`.
4. Open Serial Monitor at `9600`.
5. Open the browser button page using the address printed by the sketch or a teacher-provided shortcut.
6. Verify ON and OFF actions before class and keep a known-good log sample.
7. If L2 or L3 needs an unknown-message example, the teacher may open `/teacher/blink-demo` and keep that route hidden from students.

## Recovery Steps（恢复步骤）

1. Check ESP32 USB power and Serial Monitor speed.
2. Confirm the teacher browser page is the prepared local entry.
3. Confirm each button press increments `seq`.
4. If the browser page cannot be opened, switch to the known-good log sample and continue the model lesson.
5. Students record the evidence but do not troubleshoot Wi-Fi or browser setup.

## Student Boundary（学生边界）

Students do not configure Wi-Fi, enter or change passwords, edit HTML, edit route code, use cloud services, use public internet, create accounts, compare protocols, or install browser tooling. The learning target is the evidence chain:

```text
Remote Action -> Control Message -> Local Receive -> Interpret -> Local Output
```
