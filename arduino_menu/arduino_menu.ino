#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <CREDENTIALS.h>

// ===== WiFi =====
const char* ssid = SSID;
const char* password = PASSWORD;

// ===== JSON URL =====
const char* menuUrl = JSON_URL;


void setup() {
  Serial.begin(115200);
  delay(1000);

  WiFi.begin(ssid, password);

  Serial.print("Yhdistetään WiFiin");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nWiFi yhdistetty");
  Serial.println(WiFi.localIP());

  fetchAndPrintMenu();
}


void loop() {
  // päivitysväli esim. 10 min
  delay(600000);
  fetchAndPrintMenu();
}


void fetchAndPrintMenu() {

  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("Ei WiFi-yhteyttä");
    return;
  }

  HTTPClient http;
  http.begin(menuUrl);

  int code = http.GET();

  if (code == 404) {
    Serial.printf("HTTP virhe: %d\n", code);
    http.end();
    return;
  }

  String payload = http.getString();
  http.end();

  const size_t capacity = 40 * 1024;
  DynamicJsonDocument doc(capacity);

  DeserializationError error = deserializeJson(doc, payload);

  if (error) {
    Serial.print("JSON parse virhe: ");
    Serial.println(error.c_str());
    return;
  }

  Serial.println("\n================ RUOKALISTA ================\n");

  for (JsonObject restaurant : doc.as<JsonArray>()) {

    const char* name = restaurant["restaurant"];
    Serial.println(name);
    Serial.println("--------------------------------");

    JsonArray menuDays = restaurant["menu"];

    for (JsonObject day : menuDays) {

      const char* date = day["date"];
      const char* dayName = day["day"];

      Serial.printf("\n%s (%s)\n", dayName, date ? date : "-");

      JsonArray items = day["menu"];

      for (const char* item : items) {
        Serial.print("  - ");
        Serial.println(item);
      }
    }

    Serial.println("\n");
  }

  Serial.println("===========================================\n");
}