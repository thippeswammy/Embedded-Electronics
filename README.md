# Arduino — Microcontroller, Mechatronics & IoT Projects

A collection of nine hands-on Arduino and ESP8266 projects spanning automotive CAN communication, computer-vision servo tracking, ultrasonic sensing & object counting, Arduino IoT Cloud water management, traffic control, and peripheral drivers.

**Project Showcase:** [thippeswammy.github.io/Arduino/](https://thippeswammy.github.io/Arduino/) · [Portfolio Details](https://thippeswammy.github.io/?open=details#repo-arduino)

## Featured Builds

| Project | Folder | Highlights |
| --- | --- | --- |
| **Smart Water Manager (IoT)** | [`SmartWaterManager/`](./SmartWaterManager/) | ESP8266 + Arduino IoT Cloud water-level, temperature & humidity monitoring (DHT11, analog water sensor, relay pump, 16x2 I2C LCD) with automatic/manual modes |
| **Ultrasonic Object Counter** | [`UltrasonicObjectCounter/`](./UltrasonicObjectCounter/) | Dual side-by-side HC-SR04 ultrasonic sensors tracking object entry/exit direction, live occupancy count, and indicator actuation |
| **Obstacle-Avoidance Car** | [`ObstacleAvoidanceCar/`](./ObstacleAvoidanceCar/) | 4-motor autonomous obstacle-avoiding rover using HC-SR04 ultrasonic ranging and Adafruit Motor Shield |
| **MCP2515 CAN Bus** | [`CAN_Communication/`](./CAN_Communication/) | 500 kbps automotive CAN messaging over SPI with MCP2515 transceivers |
| **OpenCV Face-Tracking Gimbal** | [`FaceTrackingSystem/`](./FaceTrackingSystem/) | Python Haar-cascade face tracking driving a 2-axis pan/tilt Arduino servo rig over serial |
| **Two-Way Traffic Signal** | [`TrafficSignal/`](./TrafficSignal/) | Timed 6-LED two-way intersection controller |
| **16x2 LCD Dashboard (I2C)** | [`ArduinoLcdWithI2c/`](./ArduinoLcdWithI2c/) | Character LCD telemetry layout documented for I2C backpack wiring |
| **16x2 LCD Dashboard (Parallel)** | [`ArduinoLcdWithoutI2c/`](./ArduinoLcdWithoutI2c/) | 4-bit parallel `LiquidCrystal` status dashboard |
| **Servo Control** | [`servo_control/`](./servo_control/) | SG90 hobby servo sweep controller |
