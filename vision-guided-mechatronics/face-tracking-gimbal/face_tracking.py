#!/usr/bin/env python3
"""OpenCV Haar-cascade face tracking -> Arduino Uno.

Supports both hardware modes cleanly:
  --mode servo     -> sends X<cx>Y<cy> coordinates to PanTiltTracker.ino
  --mode direction -> sends L/R/U/D/Q/E/Z/X/0 commands to DirectionalController.ino
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CASCADE = REPO_ROOT / "shared" / "models" / "haarcascade_frontalface_default.xml"
sys.path.insert(0, str(REPO_ROOT / "shared" / "python"))

from serial_bridge import ArduinoBridge, add_serial_args  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Haar-cascade face tracking for Arduino pan/tilt or directional control.")
    parser.add_argument("--mode", choices=("servo", "direction"), default="servo", help="Serial protocol mode (default: servo).")
    parser.add_argument("--camera", type=int, default=0, help="Camera index (default: 0).")
    parser.add_argument("--cascade", default=str(DEFAULT_CASCADE), help="Path to Haar cascade XML.")
    parser.add_argument("--width", type=int, default=640, help="Frame width (default: 640).")
    parser.add_argument("--height", type=int, default=480, help="Frame height (default: 480).")
    parser.add_argument("--deadzone", type=float, default=30.0, help="Center deadzone radius in px (default: 30).")
    add_serial_args(parser)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    import cv2

    cascade = cv2.CascadeClassifier(args.cascade)
    if cascade.empty():
        print(f"Failed to load Haar cascade: {args.cascade}", file=sys.stderr)
        return 1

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
                frame = cv2.flip(cv2.resize(frame, (args.width, args.height)), 1)
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6, minSize=(40, 40))

                if len(faces) > 0:
                    # Track the largest face in frame
                    x, y, w, h = max(faces, key=lambda b: b[2] * b[3])
                    cx, cy = x + w // 2, y + h // 2
                    if args.mode == "servo":
                        bridge.send_xy(cx, cy)
                    else:
                        bridge.send_direction(cx - args.width / 2.0, cy - args.height / 2.0, deadzone=args.deadzone)

                    cv2.circle(frame, (cx, cy), 3, (0, 255, 0), -1)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
                elif args.mode == "direction":
                    bridge.send("0")

                dz = int(args.deadzone)
                cv2.rectangle(frame, (args.width // 2 - dz, args.height // 2 - dz),
                              (args.width // 2 + dz, args.height // 2 + dz), (255, 255, 255), 2)
                cv2.imshow(f"Face Tracking ({args.mode})", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            cap.release()
            cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
