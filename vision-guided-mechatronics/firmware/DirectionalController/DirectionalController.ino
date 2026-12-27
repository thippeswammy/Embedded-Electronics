// 8-way directional LED / motor output controller over 9600-baud serial.
// Shared firmware for HSV Fire Detection and Directional Face Tracking.
// Commands: 'L', 'R', 'U', 'D', 'Q' (Up-Left), 'E' (Up-Right),
//           'Z' (Down-Left), 'X' (Down-Right), '0' (All OFF).

const int PIN_LEFT = 13;
const int PIN_UP = 12;
const int PIN_RIGHT = 11;
const int PIN_DOWN = 10;

void setOutputs(bool left, bool up, bool right, bool down) {
  digitalWrite(PIN_LEFT, left ? HIGH : LOW);
  digitalWrite(PIN_UP, up ? HIGH : LOW);
  digitalWrite(PIN_RIGHT, right ? HIGH : LOW);
  digitalWrite(PIN_DOWN, down ? HIGH : LOW);
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_LEFT, OUTPUT);
  pinMode(PIN_UP, OUTPUT);
  pinMode(PIN_RIGHT, OUTPUT);
  pinMode(PIN_DOWN, OUTPUT);
  setOutputs(false, false, false, false);
}

void loop() {
  if (!Serial.available()) {
    return;
  }

  char cmd = Serial.read();
  switch (cmd) {
    case 'L': setOutputs(true,  false, false, false); break;
    case 'U': setOutputs(false, true,  false, false); break;
    case 'R': setOutputs(false, false, true,  false); break;
    case 'D': setOutputs(false, false, false, true);  break;
    case 'Q': setOutputs(true,  true,  false, false); break;
    case 'E': setOutputs(false, true,  true,  false); break;
    case 'X': setOutputs(false, false, true,  true);  break;
    case 'Z': setOutputs(true,  false, false, true);  break;
    case '0':
    default:  setOutputs(false, false, false, false); break;
  }
}
