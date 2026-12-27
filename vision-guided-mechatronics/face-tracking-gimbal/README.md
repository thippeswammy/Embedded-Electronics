# Face Tracking Gimbal & Directional Control

Unified OpenCV Haar-cascade face tracker using the single shared model at [`../../shared/models/haarcascade_frontalface_default.xml`](../../shared/models/haarcascade_frontalface_default.xml).

- **`--mode servo`**: Drives [`../firmware/PanTiltTracker/`](../firmware/PanTiltTracker/) (`X<cx>Y<cy>`).
- **`--mode direction`**: Drives [`../firmware/DirectionalController/`](../firmware/DirectionalController/) (`L/R/U/D/Q/E/Z/X/0`).

```bash
python3 face_tracking.py --mode servo --dry-run
python3 face_tracking.py --mode direction --port /dev/ttyUSB0
```
