# Bidirectional Ultrasonic Object Counter

Dual side-by-side **HC-SR04** ultrasonic sensor state machine on **Arduino Uno** that tracks entry (`Sensor 1 → Sensor 2`) and exit (`Sensor 2 → Sensor 1`) direction, maintains live occupancy count (`numberOfAnimal`), rejects aborted half-crossings, and keeps the indicator light ON whenever occupancy `> 0`.

- **Pins**: Sensor 1 (`trig=2, echo=3`), Sensor 2 (`trig=4, echo=5`), Light/Relay output (`6`), detection threshold `40 cm`.
- **Firmware**: [`firmware/UltrasonicObjectCounter/UltrasonicObjectCounter.ino`](./firmware/UltrasonicObjectCounter/UltrasonicObjectCounter.ino).
