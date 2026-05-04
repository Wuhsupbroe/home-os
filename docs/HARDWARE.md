# Hardware Bill of Materials (BOM)

## Server (Raspberry Pi)
- **Raspberry Pi 4 or 5** (Server brain)
- **MicroSD card 32GB+** (Samsung Endurance Pro) - OS + Database
- **USB-C power supply 5V 3A** - Always-on power

## Electronics (Per Screen)
*Order everything x2 for two screens*
- **ESP32-WROOM-32 dev board 38-pin** (Main controller)
- **ILI9341 2.4" TFT LCD SPI XPT2046 touch** (Display + Touch)
- **INMP441 I2S digital microphone module** (Voice input)
- **TP4056 USB-C module WITH protection** (Battery charging)
- **3.7V LiPo 2500mAh JST connector** (Portable power)
- **AMS1117-3.3V regulator** (Voltage regulation)
- **100nF ceramic capacitor 50V** (Decoupling caps)
- **10uF electrolytic cap 25V** (Rail stabilization)
- **Tactile push button 6mm** (Page navigation)

## Tools Needed
- Soldering iron kit with stand + tips
- Wire strippers / cutters
- Helping hands / PCB holder
- Multimeter basic
- Hot glue gun mini
- Solder wire 60/40 0.8mm
- Jumper wire kit M-F assorted

## Wiring Guide

**ESP32 → ILI9341 LCD (SPI)**
- MOSI -> GPIO 23
- CLK -> GPIO 18
- CS -> GPIO 5
- DC -> GPIO 2
- RST -> GPIO 4
- MISO -> GPIO 19

**ESP32 → XPT2046 touch (shared SPI bus)**
- T_CLK -> GPIO 18 (shared)
- T_CS -> GPIO 15
- T_DIN -> GPIO 23 (shared)
- T_DO -> GPIO 19 (shared)
- T_IRQ -> GPIO 36 (optional)

**ESP32 → INMP441 mic (I2S)**
- SCK -> GPIO 14
- WS (LRCLK) -> GPIO 13
- SD (data) -> GPIO 34 (input-only pin)
- L/R -> GND (left channel)
- VDD -> 3.3V
- GND -> GND

**Power**
- LiPo (+) → TP4056 BAT+ → TP4056 OUT+ → ESP32 VIN
- All GND pins tied together
- 100nF cap across VCC/GND at each IC
- 10uF cap on 3.3V rail
