#include <WiFi.h>
#include <esp_now.h>
#include <string.h>

const char pairId[] = "PAIR01";

struct WirelessMessage {
  char pair[8];
  unsigned long seq;
  char text[20];
};

void printInterpretation(const WirelessMessage &message) {
  Serial.print("INTERPRET:seq=");
  Serial.print(message.seq);
  Serial.print(" ");

  if (strcmp(message.text, "STATE:ON") == 0) {
    Serial.println("STATE_IS_ON");
  } else if (strcmp(message.text, "STATE:OFF") == 0) {
    Serial.println("STATE_IS_OFF");
  } else {
    Serial.println("NO_MATCH");
  }
}

void handleIncomingMessage(const uint8_t *incomingData, int len) {
  if (len != sizeof(WirelessMessage)) {
    return;
  }

  WirelessMessage message = {};
  memcpy(&message, incomingData, sizeof(message));

  if (strncmp(message.pair, pairId, sizeof(message.pair)) != 0) {
    return;
  }

  Serial.print("RECEIVED:seq=");
  Serial.print(message.seq);
  Serial.print(" ");
  Serial.println(message.text);

  printInterpretation(message);
}

#if defined(ESP_ARDUINO_VERSION_MAJOR) && ESP_ARDUINO_VERSION_MAJOR >= 3
void onDataRecv(const esp_now_recv_info_t *info, const uint8_t *incomingData, int len) {
  handleIncomingMessage(incomingData, len);
}
#else
void onDataRecv(const uint8_t *mac, const uint8_t *incomingData, int len) {
  handleIncomingMessage(incomingData, len);
}
#endif

void setup() {
  Serial.begin(9600);
  WiFi.mode(WIFI_STA);

  Serial.print("ROLE:RECEIVER pair=");
  Serial.println(pairId);

  if (esp_now_init() != ESP_OK) {
    Serial.println("RECEIVER_SETUP:ESP_NOW_INIT_FAILED");
    return;
  }

  esp_now_register_recv_cb(onDataRecv);
}

void loop() {
  delay(1000);
}
