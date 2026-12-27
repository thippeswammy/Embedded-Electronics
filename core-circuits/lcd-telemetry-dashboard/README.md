# 16×2 LCD Telemetry Dashboard (Parallel & I2C)

AgVENTURE 16×2 character LCD telemetry layout (`Motor`, `Lev`, `Temp`, `H%`) provided in both hardware wiring modes:

- **4-bit Parallel** (`LiquidCrystal`): [`firmware/LcdDashboardParallel/LcdDashboardParallel.ino`](./firmware/LcdDashboardParallel/LcdDashboardParallel.ino) — pins `RS=12, E=11, D4=5, D5=4, D6=3, D7=2`, PWM contrast on pin `6`.
- **2-wire I2C Backpack** (`LiquidCrystal_I2C`): [`firmware/LcdDashboardI2c/LcdDashboardI2c.ino`](./firmware/LcdDashboardI2c/LcdDashboardI2c.ino) — I2C address `0x27` (`SDA=A4, SCL=A5` on Uno).
