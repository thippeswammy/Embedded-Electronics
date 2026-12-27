# Embedded-Electronics

[![Verify Firmware, Python & Hygiene](https://github.com/thippeswammy/Embedded-Electronics/actions/workflows/verify.yml/badge.svg)](https://github.com/thippeswammy/Embedded-Electronics/actions/workflows/verify.yml)

Unified repository of **Arduino, ESP8266 IoT, automotive CAN bus, ultrasonic robotics, and vision-guided mechatronics** builds — with zero duplicated firmware, automated `arduino-cli` compilation checks, and clean version tracking.

**Interactive Showcase:** [thippeswammy.github.io/Embedded-Electronics/](https://thippeswammy.github.io/Embedded-Electronics/) · [Portfolio Details](https://thippeswammy.github.io/?open=details#repo-embedded-electronics)

---

## Hardware Demo Previews

| Object Entry-Exit & Movement Tracker (Video) | Smart Water Manager v2 (IoT Cloud) | Two-Way Traffic Signal |
| :---: | :---: | :---: |
| [![Object Entry-Exit Tracker Demo](assets/portfolio/object_entry_exit_tracker.poster.webp)](https://thippeswammy.github.io/Embedded-Electronics/#demos) | [![Smart Water Manager v2](assets/portfolio/iot_irrigation_01.webp)](https://thippeswammy.github.io/Embedded-Electronics/#demos) | [![Traffic Signal Prototype](assets/portfolio/traffic_control_01.webp)](https://thippeswammy.github.io/Embedded-Electronics/#demos) |

---

## Project Index

### 1. IoT & Smart Agriculture
| Project | Path | Target Board | Summary |
| --- | --- | --- | --- |
| **Smart Water Manager (v1 → v2)** | [`iot-smart-agriculture/smart-water-manager/`](./iot-smart-agriculture/smart-water-manager/) | ESP8266 NodeMCU v2 | Evolved from **v1 (`AgriGuard`)** environmental cloud telemetry to **v2 (`SmartWaterManager` / AgVENTURE)** with 16×2 I2C LCD, active-LOW pump relay, `<= 40%` auto-irrigation, and cloud Auto/Manual sync. |

### 2. Vision-Guided Mechatronics
Shared Arduino Uno firmware ([`vision-guided-mechatronics/firmware/`](./vision-guided-mechatronics/firmware/)) powers four Python computer-vision controllers via [`shared/python/serial_bridge.py`](./shared/python/serial_bridge.py) (supporting `--port` and `--dry-run`):

| Project | Path | Shared Firmware | Vision Stack |
| --- | --- | --- | --- |
| **Fire Tracking Gimbal (YOLOv8)** | [`vision-guided-mechatronics/fire-tracking-yolo/`](./vision-guided-mechatronics/fire-tracking-yolo/) | `PanTiltTracker` (Uno) | YOLOv8 (`FireModel.pt` via GitHub Release `models`) + spatial target lock → `X<cx>Y<cy>` |
| **Flame Direction Tracker (HSV)** | [`vision-guided-mechatronics/fire-detection-hsv/`](./vision-guided-mechatronics/fire-detection-hsv/) | `DirectionalController` (Uno) | HSV color-space flame contour tracking → 8-way `L/R/U/D/Q/E/Z/X` |
| **Face Tracking Gimbal & Direction** | [`vision-guided-mechatronics/face-tracking-gimbal/`](./vision-guided-mechatronics/face-tracking-gimbal/) | `PanTiltTracker` / `DirectionalController` | OpenCV Haar cascade (`--mode servo` or `--mode direction`) |
| **Hand-Gesture LED Controller** | [`vision-guided-mechatronics/hand-gesture-led/`](./vision-guided-mechatronics/hand-gesture-led/) | `FiveLedSerial` (Uno) | MediaPipe hand landmarks (0–5 raised fingers → 5 Arduino LEDs) |

### 3. Robotics & Automotive MCU
| Project | Path | Target Board | Summary |
| --- | --- | --- | --- |
| **Automotive CAN Bus (MCP2515)** | [`robotics-and-automotive/can-bus-mcp2515/`](./robotics-and-automotive/can-bus-mcp2515/) | Arduino Mega 2560 | 500 kbps extended-ID CAN TX/RX over SPI with MCP2515 transceivers |
| **Obstacle-Avoidance Car** | [`robotics-and-automotive/obstacle-avoidance-car/`](./robotics-and-automotive/obstacle-avoidance-car/) | Arduino Uno | 4-motor autonomous rover (Adafruit Motor Shield + HC-SR04 ranger) |
| **Object Entry-Exit and Movement Tracker** | [`robotics-and-automotive/object-entry-exit-tracker/`](./robotics-and-automotive/object-entry-exit-tracker/) | Arduino Uno | Dual HC-SR04 ultrasonic entry/exit FSM with live occupancy count & automatic lighting |

### 4. Core Circuit Builds
| Project | Path | Target Board | Summary |
| --- | --- | --- | --- |
| **Two-Way Traffic Signal** | [`core-circuits/traffic-signal-controller/`](./core-circuits/traffic-signal-controller/) | ESP8266 NodeMCU | 6-LED opposing intersection phase controller |
| **16×2 LCD Telemetry Dashboard** | [`core-circuits/lcd-telemetry-dashboard/`](./core-circuits/lcd-telemetry-dashboard/) | Arduino Uno | Both 4-bit parallel (`LiquidCrystal`) and 2-wire I2C (`LiquidCrystal_I2C`) variants |
| **Servo Sweep Controller** | [`core-circuits/servo-control/`](./core-circuits/servo-control/) | Arduino Uno | SG90 hobby servo position-sweep test bench |

---

## Verification & Maintenance

Every sketch, Python CLI script, manifest entry, and secret template is declared in [`projects.json`](./projects.json) and verified locally and in GitHub Actions (`.github/workflows/verify.yml`):

```bash
python3 scripts/verify_all.py
```

* **Zero build files or credentials committed**: `scripts/check_secrets.py` blocks non-empty Wi-Fi/Blynk/API keys, and `.gitignore` excludes build outputs and IDE files.
* **Model weights**: `FireModel.pt` is hosted under the [`models` GitHub Release](https://github.com/thippeswammy/Embedded-Electronics/releases/tag/models) to keep repository clones lightweight.
* **History preserved**: Merged from the original `Arduino` and `EceProject` repositories with full git commit history intact.
