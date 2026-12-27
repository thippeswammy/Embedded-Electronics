#!/usr/bin/env python3
"""Fail if any real Wi-Fi, Blynk, ThingSpeak, or GitHub credentials appear in tracked files."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Patterns that must never contain non-empty values
SECRET_DEFINE_RE = re.compile(
    r'^\s*#define\s+(SECRET_SSID|SECRET_OPTIONAL_PASS|SECRET_DEVICE_KEY|BLYNK_AUTH_TOKEN)\s+"([^"]+)"',
    re.MULTILINE,
)
HARDCODED_CRED_RE = re.compile(
    r'(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|char\s+(?:auth|pass|ssid)\s*\[\s*\]\s*=\s*"[^"]+")'
)
SKIP_DIRS = {".git", "__pycache__", "build", "assets"}


def scan() -> list[str]:
    findings: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in {".ino", ".h", ".hpp", ".c", ".cpp", ".py", ".json", ".yml", ".yaml", ".md"}:
            continue
        if path.name == "check_secrets.py":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        rel = path.relative_to(ROOT)

        for m in SECRET_DEFINE_RE.finditer(text):
            val = m.group(2).strip()
            if val and not val.upper().startswith("YOUR_"):
                findings.append(f"{rel}: non-empty #define {m.group(1)}")

        for m in HARDCODED_CRED_RE.finditer(text):
            findings.append(f"{rel}: potential hardcoded credential ({m.group(0)[:24]}...)")

    return findings


def main() -> int:
    issues = scan()
    if issues:
        print("SECRET SCAN FAILED:", file=sys.stderr)
        for item in issues:
            print(f"  - {item}", file=sys.stderr)
        return 1
    print("Secret scan passed (0 credentials found).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
