#!/usr/bin/env python3
"""YOLOv8 fire detection and target locking -> Arduino Uno PanTiltTracker gimbal.

Consolidates webcam, USB/IP camera, video file, and static-image fire tracking
modes into a single CLI script with spatial target-lock continuity.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "shared" / "python"))

from serial_bridge import ArduinoBridge, add_serial_args  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="YOLOv8 fire detection & pan/tilt serial tracking.")
    parser.add_argument("--model", default="FireModel.pt", help="Path to FireModel.pt (download from GitHub Releases `models`).")
    parser.add_argument("--source", default="0", help="Camera index (e.g. 0), IP camera URL, or video path.")
    parser.add_argument("--image", default=None, help="Run single-image inference instead of video stream.")
    parser.add_argument("--conf", type=float, default=0.80, help="Confidence threshold (default: 0.80).")
    parser.add_argument("--reset-frames", type=int, default=50, help="Frames before dropping target lock (default: 50).")
    parser.add_argument("--width", type=int, default=640, help="Processing frame width (default: 640).")
    parser.add_argument("--height", type=int, default=480, help="Processing frame height (default: 480).")
    add_serial_args(parser)
    return parser.parse_args()


def process_frame(frame, model, args, bridge: ArduinoBridge, lock_state: dict):
    import cv2

    frame = cv2.resize(frame, (args.width, args.height))
    limit_x = int(args.width * 0.09)
    limit_y = int(args.height * 0.09)
    detected = False

    for info in model(frame, stream=True):
        if lock_state["missed"] > args.reset_frames:
            lock_state["lx"], lock_state["ly"] = -1, -1
            lock_state["missed"] = 0

        for box in info.boxes:
            conf = float(box.conf[0])
            if conf < args.conf:
                continue
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            xm, ym = (x1 + x2) // 2, (y1 + y2) // 2
            pct = math.ceil(conf * 100)

            lx, ly = lock_state["lx"], lock_state["ly"]
            within_gate = (lx == -1 and ly == -1) or (abs(xm - lx) < limit_x and abs(ym - ly) < limit_y)

            if within_gate and not detected:
                lock_state["lx"], lock_state["ly"] = xm, ym
                lock_state["missed"] = 0
                detected = True
                bridge.send_xy(xm, ym)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                cv2.putText(frame, f"Locked fire {pct}%", (x1, max(24, y1 - 8)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            else:
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 160, 0), 2)
                cv2.putText(frame, f"fire {pct}%", (x1, max(24, y1 - 8)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 160, 0), 2)

    if not detected:
        lock_state["missed"] += 1

    cv2.rectangle(frame, (args.width // 2 - 30, args.height // 2 - 30),
                  (args.width // 2 + 30, args.height // 2 + 30), (255, 255, 255), 2)
    return frame


def main() -> int:
    args = parse_args()
    import cv2
    from ultralytics import YOLO

    model_path = Path(args.model)
    if not model_path.exists():
        print(f"Model not found: {model_path}. Download FireModel.pt from the `models` GitHub Release.", file=sys.stderr)
        return 1

    model = YOLO(str(model_path))
    lock_state = {"lx": -1, "ly": -1, "missed": 0}

    with ArduinoBridge(port=args.port, baud=args.baud, dry_run=args.dry_run) as bridge:
        if args.image:
            frame = cv2.imread(args.image)
            if frame is None:
                print(f"Could not read image: {args.image}", file=sys.stderr)
                return 1
            out = process_frame(frame, model, args, bridge, lock_state)
            cv2.imshow("YOLOv8 Fire Tracking", out)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            return 0

        source = int(args.source) if args.source.isdigit() else args.source
        cap = cv2.VideoCapture(source)
        if not cap.isOpened():
            print(f"Could not open video source: {args.source}", file=sys.stderr)
            return 1

        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                out = process_frame(frame, model, args, bridge, lock_state)
                cv2.imshow("YOLOv8 Fire Tracking", out)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            cap.release()
            cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
