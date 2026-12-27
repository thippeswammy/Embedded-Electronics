#!/usr/bin/env python3
"""MediaPipe hand-landmark finger counter (0-5) -> Arduino Uno FiveLedSerial."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "shared" / "python"))

from serial_bridge import ArduinoBridge, add_serial_args  # noqa: E402

TIP_IDS = (4, 8, 12, 16, 20)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="MediaPipe finger counting to control 5 Arduino LEDs.")
    parser.add_argument("--camera", type=int, default=0, help="Camera index (default: 0).")
    add_serial_args(parser)
    return parser.parse_args()


def count_raised_fingers(landmarks: list[tuple[int, int, int]]) -> int:
    fingers = [1 if landmarks[TIP_IDS[0]][1] > landmarks[TIP_IDS[0] - 1][1] else 0]
    for idx in range(1, 5):
        fingers.append(1 if landmarks[TIP_IDS[idx]][2] < landmarks[TIP_IDS[idx] - 2][2] else 0)
    return sum(fingers)


def main() -> int:
    args = parse_args()
    import cv2
    import mediapipe as mp

    mp_draw = mp.solutions.drawing_utils
    mp_hands = mp.solutions.hands

    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        print(f"Could not open camera {args.camera}", file=sys.stderr)
        return 1

    last_sent = -1
    with ArduinoBridge(port=args.port, baud=args.baud, dry_run=args.dry_run) as bridge:
        with mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5, max_num_hands=1) as hands:
            try:
                while True:
                    ret, image = cap.read()
                    if not ret:
                        break
                    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                    rgb.flags.writeable = False
                    results = hands.process(rgb)
                    rgb.flags.writeable = True
                    image = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)

                    total = 0
                    if results.multi_hand_landmarks:
                        hand = results.multi_hand_landmarks[0]
                        h, w = image.shape[:2]
                        lm_list = [(i, int(lm.x * w), int(lm.y * h)) for i, lm in enumerate(hand.landmark)]
                        mp_draw.draw_landmarks(image, hand, mp_hands.HAND_CONNECTIONS)
                        total = count_raised_fingers(lm_list)

                    if total != last_sent:
                        bridge.send(str(total))
                        last_sent = total

                    cv2.rectangle(image, (20, 20), (220, 95), (0, 200, 120), cv2.FILLED)
                    cv2.putText(image, f"{total} LED", (38, 74), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (15, 23, 42), 4)
                    cv2.imshow("Hand Gesture LED Control", image)
                    if cv2.waitKey(1) & 0xFF == ord("q"):
                        break
            finally:
                cap.release()
                cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
