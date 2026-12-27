#include "arduino_secrets.h"

#include "thingProperties.h"
#include <DHT.h>

// --- Pin Mapping ---
#define DHTPIN D4
#define DHTTYPE DHT11
#define WATER_LEVEL_PIN A0     // Analog Input
#define MOISTURE_PIN D5       // Digital Input (Wet/Dry)
#define LIGHT_PIN D6          // Digital Input (Light/Dark) - safe NodeMCU GPIO12

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  delay(1500);

  // Configure Pins
  pinMode(MOISTURE_PIN, INPUT);
  pinMode(LIGHT_PIN, INPUT);
  
  dht.begin();

  // Initialize Arduino IoT Cloud
  initProperties();
  ArduinoCloud.begin(ArduinoIoTPreferredConnection);
  
  // Set debug level to see connection status in Serial Monitor
  setDebugMessageLevel(2);
}

void loop() {
  ArduinoCloud.update();
  
  // 1. Read DHT11 Sensor
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  
  if (!isnan(h) && !isnan(t)) {
    humidity = h;
    temperature = t;
  }

  // 2. Read Analog Water Level (0 to 100%)
  int rawWater = analogRead(WATER_LEVEL_PIN);
  waterLevel = map(rawWater, 0, 1023, 0, 100); 

  // 3. Read Digital Sensors (Moisture & Light)
  // Ensure these variables (moisture, lightStatus) are created in your Cloud Thing
  // moisture = digitalRead(MOISTURE_PIN); 
  // lightStatus = digitalRead(LIGHT_PIN);

  // 4. Print to Serial for debugging
  Serial.print("Temp: "); Serial.print(temperature);
  Serial.print("C | Hum: "); Serial.print(humidity);
  Serial.print("% | Water: "); Serial.print(waterLevel);
  Serial.println("%");
  
  delay(2000); // Send data every 2 seconds
}

// These functions are required by the Cloud but can remain empty
void onTemperatureChange() {}
void onHumidityChange() {}
void onWaterLevelChange() {}
void onLightIntensityChange() {}