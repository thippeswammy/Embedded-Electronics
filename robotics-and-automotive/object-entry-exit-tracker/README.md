# Object Entry-Exit and Movement Tracker

Dual side-by-side **HC-SR04** ultrasonic sensor state machine on **Arduino Uno** that tracks object entry (`Sensor 1 → Sensor 2`), exit (`Sensor 2 → Sensor 1`), and movement direction, maintains live occupancy count, rejects aborted half-crossings, and keeps the indicator light ON whenever occupancy `> 0`.

- **Pins**: Sensor 1 (`trig=2, echo=3`), Sensor 2 (`trig=4, echo=5`), Light/Relay output (`6`), detection threshold `40 cm`.
- **Firmware**: [`firmware/ObjectEntryExitTracker/ObjectEntryExitTracker.ino`](./firmware/ObjectEntryExitTracker/ObjectEntryExitTracker.ino).

## Demo & Hardware

[![Object Entry-Exit and Movement Tracker Demo — Click to watch HD video](../../assets/portfolio/object_entry_exit_tracker.poster.webp)](https://thippeswammy.github.io/Embedded-Electronics/#demos)

![Dual HC-SR04 Wiring & Indicator LED](../../assets/portfolio/object_entry_exit_hardware.webp)
