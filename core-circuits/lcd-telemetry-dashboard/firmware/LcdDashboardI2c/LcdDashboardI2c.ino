#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

int waterLevel = 20;
int tempC = 35;
int humidityPct = 50;
bool motorRelay = true;

void setup() {
  lcd.init();
  lcd.backlight();
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("   Welcome  To  ");
  lcd.setCursor(0, 1);
  lcd.print("    AgVENTURE   ");
  delay(2000);
}

void loop() {
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("Motor:");
  lcd.print(motorRelay ? "On  " : "OFF ");

  lcd.setCursor(10, 0);
  lcd.print("Lev:");
  lcd.print(waterLevel);

  lcd.setCursor(0, 1);
  lcd.print("Temp:");
  lcd.print(tempC);
  lcd.print("c");

  lcd.setCursor(10, 1);
  lcd.print("H:");
  lcd.print(humidityPct);
  lcd.print("%");

  delay(500);
}
