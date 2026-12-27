// 2-axis pan/tilt servo gimbal + buzzer target tracker over 9600-baud serial.
// Shared firmware for YOLOv8 Fire Tracking and Haar Face Tracking.
// Protocol: "X<cx>Y<cy>" pixel coordinates in a 640x480 frame.

#include <Servo.h>

Servo servoX;
Servo servoY;

const int FRAME_WIDTH = 640;
const int FRAME_HEIGHT = 480;
const int DEADZONE = 30;
const int STEP_DEG = 1;
const int BUZZER_PIN = 2;

int xPos = 90;
int yPos = 90;
bool sweepingRight = false;

void setup() {
  Serial.begin(9600);
  servoX.attach(9);
  servoY.attach(10);
  pinMode(BUZZER_PIN, OUTPUT);
  servoX.write(xPos);
  servoY.write(yPos);
}

void loop() {
  if (Serial.available() > 0) {
    if (Serial.read() == 'X') {
      int xMid = Serial.parseInt();
      if (Serial.read() == 'Y') {
        int yMid = Serial.parseInt();

        digitalWrite(BUZZER_PIN, HIGH);

        if (xMid > FRAME_WIDTH / 2 + DEADZONE) xPos += STEP_DEG;
        if (xMid < FRAME_WIDTH / 2 - DEADZONE) xPos -= STEP_DEG;
        if (yMid < FRAME_HEIGHT / 2 - DEADZONE) yPos -= STEP_DEG;
        if (yMid > FRAME_HEIGHT / 2 + DEADZONE) yPos += STEP_DEG;

        xPos = constrain(xPos, 0, 180);
        yPos = constrain(yPos, 0, 180);

        servoX.write(xPos);
        servoY.write(yPos);
      }
    }
  } else {
    digitalWrite(BUZZER_PIN, LOW);
    if (xPos <= 1) sweepingRight = true;
    if (xPos >= 179) sweepingRight = false;
    xPos += sweepingRight ? 1 : -1;
    servoX.write(xPos);
    delay(50);
  }
}
