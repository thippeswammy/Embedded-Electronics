# Vision-Guided Mechatronics

Python computer-vision trackers streaming compact 9600-baud serial commands to **three shared Arduino Uno sketches** (zero duplicated firmware):

| Shared Sketch | Serial Protocol | Pins | Used By |
| --- | --- | --- | --- |
| [`firmware/PanTiltTracker/`](./firmware/PanTiltTracker/) | `X<cx>Y<cy>` (640×480) | Servo X=`9`, Servo Y=`10`, Buzzer=`2` | `fire-tracking-yolo`, `face-tracking-gimbal --mode servo` |
| [`firmware/DirectionalController/`](./firmware/DirectionalController/) | `L/R/U/D/Q/E/Z/X/0` | Left=`13`, Up=`12`, Right=`11`, Down=`10` | `fire-detection-hsv`, `face-tracking-gimbal --mode direction` |
| [`firmware/FiveLedSerial/`](./firmware/FiveLedSerial/) | `'0'`–`'5'` | LEDs `13, 12, 11, 10, 9` | `hand-gesture-led` |

All Python scripts share [`shared/python/serial_bridge.py`](../shared/python/serial_bridge.py) and support `--dry-run` for hardware-free testing.
