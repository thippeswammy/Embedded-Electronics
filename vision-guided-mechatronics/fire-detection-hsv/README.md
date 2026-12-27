# Flame Direction Tracker (HSV Color)

Classical OpenCV HSV flame color-space segmentation (`[0, 100, 100]`–`[20, 255, 255]`) with morphological noise filtering that sends 8-way directional commands (`L/R/U/D/Q/E/Z/X/0`) to [`../firmware/DirectionalController/`](../firmware/DirectionalController/).

```bash
python3 fire_detection_hsv.py --camera 0 --dry-run
python3 fire_detection_hsv.py --camera 0 --port /dev/ttyUSB0
```
