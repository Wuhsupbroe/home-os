# Software Architecture & Setup

## Pi Server
**Stack**: Python 3.11+, FastAPI, WebSockets, aiosqlite, Whisper, Claude API.

**Setup Instructions**:
1. Flash Raspberry Pi OS Lite (64-bit) onto MicroSD.
2. Clone repository to Pi.
3. Create a virtual environment: `python3 -m venv venv && source venv/bin/activate`
4. Install requirements: `pip install -r server/requirements.txt`
5. Run server: `uvicorn server.main:app --host 0.0.0.0 --port 8000 --ws websockets`
6. Expose securely via Cloudflare Tunnel for mobile access outside network.

## ESP32 Firmware
**Stack**: PlatformIO (C++), TFT_eSPI, XPT2046_Touchscreen, ArduinoWebsockets, ArduinoJson, ESP-IDF I2S.

**Setup Instructions**:
1. Install VSCode and the PlatformIO extension.
2. Open the `firmware/` folder in PlatformIO.
3. Configure your Wi-Fi credentials and Pi IP address in `src/main.cpp`.
4. Connect ESP32 via USB and click `Upload` in PlatformIO.

## Web Dashboard (PWA)
**Stack**: React, Vite, Vanilla CSS.

**Setup Instructions**:
1. Install Node.js.
2. Go to `webapp/` and run `npm install`.
3. Run dev server: `npm run dev`.
4. Build for production: `npm run build`, and serve statically from the FastAPI server.
