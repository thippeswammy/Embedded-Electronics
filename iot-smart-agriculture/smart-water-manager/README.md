# Smart Water Manager (AgVENTURE) — Version Evolution (`v1` → `v2`)

ESP8266 NodeMCU v2 + Arduino IoT Cloud smart agriculture & automated irrigation controller. Both iterations are preserved in chronological order so the progression from basic cloud telemetry to closed-loop pump control is clear.

## Version History

| Version | Folder | Hardware & Cloud Features | Status |
| --- | --- | --- | --- |
| **v1 — `AgriGuard`** | [`firmware/v1_AgriGuard/`](./firmware/v1_AgriGuard/) | DHT11 (`D4`), analog water level (`A0`), soil moisture (`D5`) & light (`D6`) digital hooks, Arduino IoT Cloud telemetry (`waterLevel`, `temperature`, `humidity`, `light_Intensity`), Serial monitor output. | Early telemetry prototype |
| **v2 — `SmartWaterManager` (AgVENTURE)** | [`firmware/v2_SmartWaterManager/`](./firmware/v2_SmartWaterManager/) | Adds **16×2 I2C LCD** (`0x27`, `SDA=D6, SCL=D7`), **active-LOW relay pump (`D1`)**, **automatic irrigation (`waterLevel <= 40%`)**, and **cloud-synchronized Auto/Manual override** (`isAutomatic` `"0"`/`"1"`/`"2"` + `motorRelay`). | **Latest / Production** |

## Credentials Setup
Never commit Wi-Fi or Arduino IoT Cloud keys. Fill in the empty placeholders inside `arduino_secrets.h` locally before flashing (`SECRET_SSID`, `SECRET_OPTIONAL_PASS`, `SECRET_DEVICE_KEY`).

## Hardware & Cloud Dashboard

| Control Unit & LCD | Pump & Relay Assembly | Arduino IoT Cloud Telemetry |
| :---: | :---: | :---: |
| ![SmartWaterManager Hardware](../../assets/portfolio/iot_irrigation_01.webp) | ![Water Pump Relay](../../assets/portfolio/iot_irrigation_02.webp) | ![Arduino IoT Cloud Dashboard](../../assets/portfolio/iot_water_dashboard.webp) |
