#include <mcp_can.h>
#include <SPI.h>

MCP_CAN CAN0(10);        // MCP2515 CS pin on pin 10
unsigned char len = 0;
unsigned char rxBuf[8];  // Buffer to hold received CAN data
unsigned long rxId;      // Variable to store received CAN ID
const int LED_PIN = 53;  // Status/error LED pin (Arduino Mega 2560)

const unsigned long TARGET_CAN_ID = 0x12910109;
byte txData[8] = {0x00, 0x66, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00};

void setup() {
  Serial.begin(115200);

  // Initialize MCP2515 (8 MHz crystal) at 500 kbps
  if (CAN0.begin(MCP_ANY, CAN_500KBPS, MCP_8MHZ) == CAN_OK) {
    Serial.println("MCP2515 Initialized Successfully!");
  } else {
    Serial.println("Error Initializing MCP2515...");
  }

  CAN0.setMode(MCP_NORMAL);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  // Transmit extended 29-bit CAN frame
  byte sndStat = CAN0.sendMsgBuf(TARGET_CAN_ID, 1, 8, txData);
  Serial.print("sndStat=");
  Serial.println(sndStat);

  if (sndStat == CAN_OK) {
    Serial.println("Message to ID 0x12910109 Sent Successfully!");
  } else {
    Serial.println("Error Sending Message to ID 0x12910109...");
    digitalWrite(LED_PIN, HIGH);
    delay(1000);
    digitalWrite(LED_PIN, LOW);
  }

  // Check if any CAN message is received
  if (CAN0.checkReceive() == CAN_MSGAVAIL) {
    CAN0.readMsgBuf(&rxId, &len, rxBuf);

    Serial.print("Received message with ID: 0x");
    Serial.println(rxId, HEX);

    // Trigger LED when matching CAN ID is received
    if ((rxId & 0x1FFFFFFFUL) == TARGET_CAN_ID) {
      digitalWrite(LED_PIN, HIGH);
      delay(1000);
      Serial.println("Received message triggered LED ON!");
    }
  }

  digitalWrite(LED_PIN, LOW);
  delay(100);
}
