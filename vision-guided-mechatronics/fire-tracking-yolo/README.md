# Fire Tracking Gimbal (YOLOv8)

Real-time YOLOv8 flame detector with spatial target-lock continuity (`--reset-frames 50`, 9% lock gate) streaming `X<cx>Y<cy>` coordinates to [`../firmware/PanTiltTracker/`](../firmware/PanTiltTracker/).

## Model Weights (`FireModel.pt`)
Download `FireModel.pt` (21.5 MB) from the [`models` GitHub Release](https://github.com/thippeswammy/Embedded-Electronics/releases/tag/models) into this directory (or pass `--model /path/to/FireModel.pt`).

## Usage
```bash
# Dry-run without Arduino connected (webcam, IP camera, video, or image)
python3 fire_tracking_yolo.py --model FireModel.pt --source 0 --dry-run

# Drive PanTiltTracker on Arduino Uno
python3 fire_tracking_yolo.py --model FireModel.pt --source 0 --port /dev/ttyUSB0
```
