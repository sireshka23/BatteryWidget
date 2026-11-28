# 🔋 BatteryWidget — Minimalist Wireless Device Battery Widget for Windows

A lightweight floating overlay widget for Windows that displays the exact real-time battery percentage of your wireless mouse and headset right next to the system clock. It runs completely standalone, requires no bloated vendor software (such as G HUB or Synapse), and has virtually zero system impact (~15 MB RAM, 0% CPU).

## ✨ Features
* **Dual Indicator:** Simultaneously displays battery levels for both your mouse (`🖱`) and headset (`🎧`).
* **Color-Coded Status:** Green (> 45%), Yellow (21–45%), Red (≤ 20%).
* **Smart Alerts:** One-time pop-up notification with an audio alert when battery drops to **15% or lower**.
* **Free Positioning:** Drag and drop anywhere on the screen; the widget automatically remembers its position.
* **Autostart:** Toggle automatic startup with Windows in one click via the right-click context menu.

---

## 🎮 Supported Devices

### 1. All Bluetooth Devices (Any Brand)
Any wireless mouse or headset connected directly to Windows via Bluetooth without a USB dongle (as long as Windows reports its battery level):
* **Mice:** Logitech MX Master / Anywhere, Razer (BT mode), Microsoft, Apple Magic Mouse, etc.
* **Headsets:** AirPods, Samsung Galaxy Buds, Sony WH/WF, JBL, Marshall, Logitech G435 (BT mode), etc.

### 2. Compx / Royuan Chipset Mice (`VID 0x3151`, 2.4 GHz)
* **Attack Shark:** R1, R2, R3, R7, X3, X6, X11
* **Ajazz:** AJ139 Pro, AJ199, AJ159
* **Darmoshark:** M3, M3s, N3
* **VGN / VXE:** Dragonfly F1, R1
* **Zaopin:** Z1 Pro, Z2

### 3. Logitech Mice (HID++ 2.0, 2.4 GHz)
* **LIGHTSPEED:** G Pro Wireless, G Pro X Superlight (1 / 2), G305, G502 Wireless / X Plus, G703, G903
* **Unifying / Logi Bolt:** MX Master 2S / 3 / 3S, MX Anywhere 2S / 3 / 3S, M720 Triathlon

### 4. Wireless Gaming Headsets (2.4 GHz USB Dongle)
* **Logitech:** G435 (built-in Holtek driver), G433, G533, G535, G633, G635, G733, G933, G935, G Pro X Wireless
* **HyperX:** Cloud II Wireless, Cloud Alpha Wireless, Cloud Flight / S, Cloud Stinger Core Wireless
* **SteelSeries:** Arctis 1 / 7 / 7+ / 9 / Pro Wireless, Arctis Nova 4 / 7 / Pro
* **Razer:** BlackShark V2 Pro, Barracuda / X / Pro, Kraken V3 Pro, Nari / Ultimate
* **Corsair:** HS70 Pro, HS80 RGB Wireless, Void Pro / Elite Wireless, Virtuoso RGB Wireless
* **Other Brands:** Roccat Elo 7.1 Air, ASUS ROG Fusion / Delta, Sennheiser GSP 370 / 670

---

## 🚀 Installation & Usage
1. Go to the **[Releases](../../releases)** section on the right and download **`BatteryWidget.exe`**.
2. Double-click the file to launch it *(on first launch, Windows SmartScreen may show a warning — click "More info → Run anyway")*.
3. Left-click and drag the widget to place it anywhere on your screen (e.g., right above the system clock).
4. **Right-click** the widget to open the context menu:
   * **Refresh** — Force an immediate battery check
   * **Autostart On/Off** — Enable or disable launch on Windows startup
   * **Exit** — Close the widget

---

## 🙏 Credits & Acknowledgments
This project relies on open-source reverse-engineering work from:
* [DsGrilo/G435-Battery-app](https://github.com) — Logitech G435 (`046D:0ADF`) receiver protocol
* [Sapd/HeadsetControl](https://github.com) — Support for wireless USB gaming headsets
