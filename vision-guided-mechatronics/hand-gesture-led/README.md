# Hand-Gesture LED Controller (MediaPipe)

Counts raised fingers (`0`–`5`) via MediaPipe hand landmarks and sends the digit over 9600-baud serial to [`../firmware/FiveLedSerial/`](../firmware/FiveLedSerial/) (Arduino Uno pins `13`–`9`).

```bash
python3 hand_gesture_led.py --camera 0 --dry-run
python3 hand_gesture_led.py --camera 0 --port /dev/ttyUSB0
```
