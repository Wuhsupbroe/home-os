#include <Arduino.h>
#include <WiFi.h>
#include <SPI.h>
#include <TFT_eSPI.h>
#include <XPT2046_Touchscreen.h>
#include <ArduinoWebsockets.h>
#include <ArduinoJson.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* websockets_server_host = "192.168.1.100"; // Pi IP Address
const uint16_t websockets_server_port = 8000;

TFT_eSPI tft = TFT_eSPI();
#define TOUCH_CS 15
XPT2046_Touchscreen ts(TOUCH_CS);

using namespace websockets;
WebsocketsClient client;

void onMessageCallback(WebsocketsMessage message) {
    Serial.print("Got Message: ");
    Serial.println(message.data());
    
    StaticJsonDocument<512> doc;
    DeserializationError error = deserializeJson(doc, message.data());
    if (error) {
        Serial.println("JSON parse failed");
        return;
    }
    
    if (doc["type"] == "state_update") {
        String timeStr = doc["widgets"]["time"];
        tft.fillScreen(TFT_BLACK);
        tft.setTextColor(TFT_WHITE);
        tft.setTextDatum(MC_DATUM);
        tft.drawString(timeStr, 160, 120, 4);
    }
}

void onEventsCallback(WebsocketsEvent event, String data) {
    if(event == WebsocketsEvent::ConnectionOpened) {
        Serial.println("Connnection Opened");
    } else if(event == WebsocketsEvent::ConnectionClosed) {
        Serial.println("Connnection Closed");
    }
}

void setup() {
    Serial.begin(115200);
    
    // Init display
    tft.init();
    tft.setRotation(1);
    tft.fillScreen(TFT_BLACK);
    
    // Init touch
    ts.begin();
    ts.setRotation(1);
    
    // Connect to WiFi
    WiFi.begin(ssid, password);
    tft.drawString("Connecting WiFi...", 10, 10, 2);
    while (WiFi.status() != WL_CONNECTED) {
        delay(500);
        Serial.print(".");
    }
    tft.fillScreen(TFT_BLACK);
    tft.drawString("WiFi Connected", 10, 10, 2);
    
    // Setup Websocket
    client.onMessage(onMessageCallback);
    client.onEvent(onEventsCallback);
    
    String url = String("ws://") + websockets_server_host + ":" + String(websockets_server_port) + "/ws";
    client.connect(url);
}

void loop() {
    client.poll();
    
    // Basic Touch handler
    if (ts.touched()) {
        TS_Point p = ts.getPoint();
        // Send touch event to Pi
        if (client.available()) {
            StaticJsonDocument<200> doc;
            doc["action"] = "touch_event";
            doc["x"] = p.x;
            doc["y"] = p.y;
            String output;
            serializeJson(doc, output);
            client.send(output);
        }
        delay(200); // Debounce
    }
}
