"""Shared pyserial helper for vision-guided Arduino projects.

Supports real serial connections (`--port COM3` / `--port /dev/ttyUSB0`) as well
as `--dry-run` mode so computer-vision pipelines can be tested without hardware.
"""
from __future__ import annotations

import argparse
import time
from typing import Optional


class ArduinoBridge:
    """Thin serial wrapper with safe dry-run fallback."""

    def __init__(self, port: Optional[str] = None, baud: int = 9600, timeout: float = 0.1, dry_run: bool = False):
        self.port = port
        self.baud = baud
        self.dry_run = dry_run or not port
        self._ser = None

        if not self.dry_run:
            import serial  # lazy import so --help / --dry-run work without pyserial

            self._ser = serial.Serial(port, baud, timeout=timeout)
            time.sleep(1.5)  # allow Arduino Uno auto-reset

    def send(self, payload: str) -> None:
        if self.dry_run or self._ser is None:
            print(f"[dry-run serial] {payload}")
            return
        self._ser.write(payload.encode("utf-8"))

    def send_xy(self, x: int, y: int) -> None:
        self.send(f"X{int(x)}Y{int(y)}")

    def send_direction(self, dx: float, dy: float, deadzone: float = 30.0) -> str:
        """Map target offset (dx, dy) from frame center to DirectionalController protocol."""
        horiz = "L" if dx < -deadzone else ("R" if dx > deadzone else "")
        vert = "U" if dy < -deadzone else ("D" if dy > deadzone else "")
        code_map = {
            ("L", "U"): "Q",
            ("R", "U"): "E",
            ("L", "D"): "Z",
            ("R", "D"): "X",
            ("L", ""): "L",
            ("R", ""): "R",
            ("", "U"): "U",
            ("", "D"): "D",
            ("", ""): "0",
        }
        cmd = code_map[(horiz, vert)]
        self.send(cmd)
        return cmd

    def close(self) -> None:
        if self._ser is not None and self._ser.is_open:
            self._ser.close()

    def __enter__(self) -> "ArduinoBridge":
        return self

    def __exit__(self, *args) -> None:
        self.close()


def add_serial_args(parser: argparse.ArgumentParser) -> argparse.ArgumentParser:
    parser.add_argument("--port", default=None, help="Serial port (e.g. COM3 or /dev/ttyUSB0). Omit for dry-run.")
    parser.add_argument("--baud", type=int, default=9600, help="Serial baud rate (default: 9600).")
    parser.add_argument("--dry-run", action="store_true", help="Print serial commands without opening a hardware port.")
    return parser
