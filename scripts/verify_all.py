#!/usr/bin/env python3
"""End-to-end repository verifier for Embedded-Electronics.

Checks:
  1. All paths in projects.json & assets/portfolio/manifest.json exist.
  2. Secret hygiene scan (scripts/check_secrets.py).
  3. Python syntax (py_compile) + CLI --help smoke checks.
  4. Real firmware compilation for every Arduino/ESP8266 sketch via arduino-cli.
"""
from __future__ import annotations

import argparse
import json
import py_compile
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def collect_sketches(manifest: dict) -> list[tuple[str, str, str]]:
    seen: set[str] = set()
    sketches: list[tuple[str, str, str]] = []
    for proj in manifest["projects"]:
        for group_key in ("versions", "sketches"):
            for entry in proj.get(group_key, []):
                sk = entry["sketch"]
                if sk not in seen:
                    seen.add(sk)
                    sketches.append((entry["name"], sk, entry["fqbn"]))
    return sketches


def verify_paths(manifest: dict) -> list[str]:
    errors: list[str] = []
    for proj in manifest["projects"]:
        p = ROOT / proj["path"]
        if not p.is_dir():
            errors.append(f"Missing project dir: {proj['path']}")
        if not (p / "README.md").is_file():
            errors.append(f"Missing README.md: {proj['path']}/README.md")
        for py in proj.get("python", []):
            if not (ROOT / py).is_file():
                errors.append(f"Missing Python script: {py}")
        for demo in proj.get("demos", []):
            if not (ROOT / demo).is_file():
                errors.append(f"Missing demo asset: {demo}")

    port_manifest = ROOT / "assets" / "portfolio" / "manifest.json"
    if not port_manifest.is_file():
        errors.append("Missing assets/portfolio/manifest.json")
    else:
        pm = json.loads(port_manifest.read_text(encoding="utf-8"))
        for item in pm.get("items", []):
            for key in ("src", "poster"):
                if item.get(key) and not (ROOT / "assets" / "portfolio" / item[key]).is_file():
                    errors.append(f"Missing portfolio media: assets/portfolio/{item[key]}")
    return errors


def verify_python(manifest: dict) -> list[str]:
    errors: list[str] = []
    py_files = sorted(p for p in ROOT.rglob("*.py") if ".git" not in p.parts and "__pycache__" not in p.parts)
    for py in py_files:
        try:
            py_compile.compile(str(py), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Python syntax error in {py.relative_to(ROOT)}: {exc}")

    # CLI --help smoke check on every registered vision script
    for proj in manifest["projects"]:
        for rel_py in proj.get("python", []):
            res = subprocess.run([sys.executable, str(ROOT / rel_py), "--help"], capture_output=True, text=True)
            if res.returncode != 0:
                errors.append(f"CLI --help failed for {rel_py}: {res.stderr.strip()}")
    return errors


def verify_firmware(sketches: list[tuple[str, str, str]], arduino_cli: str) -> list[str]:
    errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="arduino-build-") as build_root:
        for name, rel_sketch, fqbn in sketches:
            sketch_dir = ROOT / rel_sketch
            if not sketch_dir.is_dir():
                errors.append(f"Missing sketch directory: {rel_sketch}")
                continue
            out_dir = Path(build_root) / sketch_dir.name
            cmd = [arduino_cli, "compile", "--fqbn", fqbn, "--build-path", str(out_dir), str(sketch_dir)]
            print(f"[compile] {name:<36} ({fqbn}) ... ", end="", flush=True)
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                print("FAIL")
                errors.append(f"Compile failed for {rel_sketch} ({fqbn}):\n{res.stderr or res.stdout}")
            else:
                print("OK")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Embedded-Electronics sketches, Python scripts, and hygiene.")
    parser.add_argument("--skip-firmware", action="store_true", help="Skip arduino-cli firmware compilation.")
    args = parser.parse_args()

    manifest = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    errors: list[str] = []

    print("1) Checking paths & manifests...")
    errors.extend(verify_paths(manifest))

    print("2) Running secret hygiene scan...")
    sec = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_secrets.py")], capture_output=True, text=True)
    if sec.returncode != 0:
        errors.append(sec.stderr.strip() or sec.stdout.strip())
    else:
        print(f"   {sec.stdout.strip()}")

    print("3) Verifying Python syntax & CLI --help...")
    errors.extend(verify_python(manifest))
    if not errors:
        print("   Python checks passed.")

    if not args.skip_firmware:
        arduino_cli = shutil.which("arduino-cli") or str(Path.home() / ".local" / "bin" / "arduino-cli")
        if not Path(arduino_cli).exists():
            errors.append("arduino-cli not found in PATH or ~/.local/bin/arduino-cli")
        else:
            sketches = collect_sketches(manifest)
            print(f"4) Compiling {len(sketches)} firmware sketches via arduino-cli...")
            errors.extend(verify_firmware(sketches, arduino_cli))

    if errors:
        print("\nVERIFICATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\nALL VERIFICATION GATES PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
