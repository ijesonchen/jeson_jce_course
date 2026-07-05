#include <WiFi.h>
#include <esp_now.h>
#include <string.h>

const char pairId[] = "PAIR01";
String messageText = "STATE:ON";
bool sendEnabled = true;
const bool simulateConnectionNotReady = false;

uint8_t broadcastAddress[] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF};
unsigned long sequenceNumber = 0;
bool espNowReady = false;

struct WirelessMessage {
  char pair[8];
  unsigned long seq;
  char text[20];
};

void printSkipped(const char *connectionStatus, unsigned long seq) {
  Serial.print("CONNECTION:");
  Serial.print(connectionStatus);
  Serial.print(" seq=");
  Serial.println(seq);
  Serial.print("SENT:SKIPPED seq=");
  Serial.print(seq);
  Serial.print(" ");
  Serial.println(messageText);
}

void setup() {
  Serial.begin(9600);
  WiFi.mode(WIFI_STA);

  Serial.print("ROLE:SENDER pair=");
  Serial.println(pairId);

  if (esp_now_init() != ESP_OK) {
    espNowReady = false;
    return;
  }

  esp_now_peer_info_t peerInfo = {};
  memcpy(peerInfo.peer_addr, broadcastAddress, 6);
  peerInfo.channel = 0;
  peerInfo.encrypt = false;

  espNowReady = (esp_now_add_peer(&peerInfo) == ESP_OK);
}

void loop() {
  sequenceNumber++;

  if (!sendEnabled) {
    printSkipped("READY", sequenceNumber);
    delay(1000);
    return;
  }

  if (!espNowReady || simulateConnectionNotReady) {
    printSkipped("NOT_READY", sequenceNumber);
    delay(1000);
    return;
  }

  WirelessMessage outgoing = {};
  strncpy(outgoing.pair, pairId, sizeof(outgoing.pair) - 1);
  outgoing.seq = sequenceNumber;
  messageText.toCharArray(outgoing.text, sizeof(outgoing.text));

  esp_err_t result = esp_now_send(broadcastAddress, (uint8_t *)&outgoing, sizeof(outgoing));
  bool sendAccepted = (result == ESP_OK);

  Serial.print("CONNECTION:");
  Serial.print(sendAccepted ? "READY" : "NOT_READY");
  Serial.print(" seq=");
  Serial.println(sequenceNumber);

  if (sendAccepted) {
    Serial.print("SENT:seq=");
  } else {
    Serial.print("SENT:SKIPPED seq=");
  }

  Serial.print(sequenceNumber);
  Serial.print(" ");
  Serial.println(messageText);

  delay(1000);
}
