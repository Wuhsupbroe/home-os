# Home OS

A fully custom home operating system built from scratch. A Raspberry Pi acts as the always-on brain, serving a real-time dashboard to portable wireless touchscreens and a mobile-optimized PWA.

## Features
- **Central Server (Raspberry Pi)**: Runs FastAPI + WebSockets, broadcasting real-time state. Local SQLite DB. Local Whisper STT.
- **Wireless Displays (ESP32)**: Portable touchscreens with built-in digital microphones for wake-word-activated AI assistant.
- **Apple-Inspired UI**: Frosted glass, soft background gradients, clean lightweight typography, and smooth animations.
- **Mobile Control**: PWA for iPhone/Android to control widgets, smart home, AI chat, and settings.
- **Home Assistant**: Full smart home integration.

## Architecture
See `docs/SOFTWARE.md` for architecture details.

## Documentation
- [Hardware & BOM](docs/HARDWARE.md)
- [Enclosure & Physical Design](docs/ENCLOSURE.md)
- [Software Setup](docs/SOFTWARE.md)
