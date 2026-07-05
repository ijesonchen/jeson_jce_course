#include <WiFi.h>
#include <WebServer.h>

const char apName[] = "CHANGE_ME_AP";
const char apPassword[] = "CHANGE_ME_123";
const int ledPin = 23;

WebServer server(80);
unsigned long sequenceNumber = 0;
bool ledOn = false;

void printEvidence(const char *buttonLabel, const char *controlText) {
  sequenceNumber++;
  Serial.print("REMOTE_ACTION:seq=");
  Serial.print(sequenceNumber);
  Serial.print(" BUTTON=");
  Serial.println(buttonLabel);

  Serial.print("CONTROL:seq=");
  Serial.print(sequenceNumber);
  Serial.print(" ");
  Serial.println(controlText);

  Serial.print("LOCAL_RECEIVE:seq=");
  Serial.print(sequenceNumber);
  Serial.print(" ");
  Serial.println(controlText);

  if (strcmp(controlText, "LED:ON") == 0) {
    ledOn = true;
    digitalWrite(ledPin, HIGH);
    Serial.print("INTERPRET:seq=");
    Serial.print(sequenceNumber);
    Serial.println(" KNOWN_CONTROL");
    Serial.print("LOCAL_OUTPUT:seq=");
    Serial.print(sequenceNumber);
    Serial.println(" LED=ON");
  } else if (strcmp(controlText, "LED:OFF") == 0) {
    ledOn = false;
    digitalWrite(ledPin, LOW);
    Serial.print("INTERPRET:seq=");
    Serial.print(sequenceNumber);
    Serial.println(" KNOWN_CONTROL");
    Serial.print("LOCAL_OUTPUT:seq=");
    Serial.print(sequenceNumber);
    Serial.println(" LED=OFF");
  } else {
    Serial.print("INTERPRET:seq=");
    Serial.print(sequenceNumber);
    Serial.println(" NO_MATCH");
    Serial.print("LOCAL_OUTPUT:seq=");
    Serial.print(sequenceNumber);
    Serial.println(" LED=UNCHANGED");
  }
}

String pageHtml() {
  return "<html><body><h1>J4-M4 Local Remote Control</h1>"
         "<p>Teacher-preconfigured local page. Students only press ON or OFF.</p>"
         "<p><a href='/on'><button>ON</button></a></p>"
         "<p><a href='/off'><button>OFF</button></a></p>"
         "</body></html>";
}

void setupRoutes() {
  server.on("/", []() {
    server.send(200, "text/html", pageHtml());
  });
  server.on("/on", []() {
    printEvidence("ON", "LED:ON");
    server.send(200, "text/html", pageHtml());
  });
  server.on("/off", []() {
    printEvidence("OFF", "LED:OFF");
    server.send(200, "text/html", pageHtml());
  });
  server.on("/teacher/blink-demo", []() {
    printEvidence("BLINK", "LED:BLINK");
    server.send(200, "text/html", pageHtml());
  });
}

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, LOW);

  WiFi.mode(WIFI_AP);
  WiFi.softAP(apName, apPassword);

  Serial.println("ROLE:LOCAL_RECEIVER");
  Serial.println("REMOTE_ENTRY:TEACHER_PRECONFIGURED_BROWSER_BUTTON");
  Serial.print("REMOTE_ENTRY_ADDRESS:");
  Serial.println(WiFi.softAPIP());

  setupRoutes();
  server.begin();
}

void loop() {
  server.handleClient();
}
