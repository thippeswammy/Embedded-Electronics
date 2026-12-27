#!/usr/bin/env python3
"""HSV flame contour detection -> Arduino Uno DirectionalController."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "shared" / "python"))

from serial_bridge import ArduinoBridge, add_serial_args  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="HSV flame detection with directional Arduino serial control.")
    parser.add_argument("--camera", type=int, default=0, help="Camera index (default: 0).")
    parser.add_argument("--min-area", type=int, default=400, help="Minimum contour area in px^2 (default: 400).")
    parser.add_argument("--deadzone", type=float, default=30.0, help="Center deadzone radius in px (default: 30).")
    add_serial_args(parser)
    return parser.parse_args()


def detect_fire(frame, bridge: ArduinoBridge, min_area: int, deadzone: float):
    import cv2
    import numpy as np

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array([0, 100, 100]), np.array([20, 255, 255]))
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    h_frame, w_frame = frame.shape[:2]

    valid = [c for c in contours if cv2.contourArea(c) >= min_area]
    if valid:
        largest = max(valid, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(largest)
        cx, cy = x + w / 2.0, y + h / 2.0
        cmd = bridge.send_direction(cx - w_frame / 2.0, cy - h_frame / 2.0, deadzone=deadzone)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.circle(frame, (int(cx), int(cy)), 4, (0, 0, 255), -1)
        cv2.putText(frame, f"CMD: {cmd}", (12, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    else:
        bridge.send("0")

    return frame


def main() -> int:
    args = parse_args()
    import cv2

    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        print(f"Could not open camera {args.camera}", file=sys.stderr)
        return 1

    with ArduinoBridge(port=args.port, baud=args.baud, dry_run=args.dry_run) as bridge:
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                result = detect_fire(frame, bridge, args.min_area, args.deadzone)
                cv2.imshow("HSV Fire Detection", result)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            cap.release()
            cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
