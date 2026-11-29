# 🔋 BatteryWidget — Minimalist Wireless Device Battery Widget for Windows

A lightweight floating overlay widget for Windows that displays the exact real-time battery percentage of your wireless **mouse**, **headset**, and **keyboard** right next to the system clock. Runs completely standalone with zero bloated vendor software (no G HUB, Synapse, or Armoury Crate required) and minimal footprint (~15 MB RAM, 0% CPU).

## ✨ Features
* **Modular Multi-Device Display:** Toggle **Mouse (`🖱`)**, **Headset (`🎧`)**, and **Keyboard (`⌨`)** indicators independently via the right-click menu.
* **Color-Coded Status:** Green (> 45%), Yellow (21–45%), Red (≤ 20%).
* **Smart Low-Battery Alerts:** One-time pop-up toast notification with sound when any enabled device drops to **15% or lower**.
* **Free Positioning:** Drag and drop anywhere on the screen; position and device preferences are saved automatically.
* **One-Click Autostart:** Enable or disable launch on Windows startup directly from the context menu.

---

## 🎮 Supported Devices

### 1. All Bluetooth Devices (Any Brand)
Any wireless mouse, headset, or keyboard connected directly to Windows via Bluetooth without a USB dongle (as long as Windows reports its battery level):
* **Mice:** Logitech MX Master / Anywhere, Razer (BT mode), Microsoft, Apple Magic Mouse, etc.
* **Headsets:** Ardor Gaming, AirPods, Samsung Galaxy Buds, Sony WH/WF, JBL, Marshall, Logitech G435 (BT mode), etc.
* **Keyboards:** Keychron, AULA (F75 / F87 / F99), Royal Kludge, Epomaker, Ajazz, Akko, MonsGeek, Logitech MX Keys / G915, Anne Pro, NuPhy, etc.

### 2. Chinese & Enthusiast 2.4 GHz Mice & Keyboards
Supports popular 2.4 GHz wireless controllers (`VID 0x3151`, `0x3554`, `0x2FE3`, `0x248A`, `0x25A7`, `0x258A`, `0x320F`):
* **Mice:** Attack Shark (R1, R2, R3, R7, X3, X6, X11), Ajazz (AJ139, AJ199, AJ159), Darmoshark (M3, N3), VGN / VXE (Dragonfly F1, R1, Mad R), Zaopin (Z1 Pro, Z2), Lamzu, WLmouse, Pulsar, Delux, Dareu, Rapoo.
* **Keyboards:** AULA, Ajazz AK820, Attack Shark K86 / X68, Royal Kludge, Dark Project, Red Square Keyrox, Leobog, Feker, Cidoo, ZMK-based custom keyboards.

### 3. Logitech Wireless Devices (HID++ 2.0, 2.4 GHz)
* **Mice:** G Pro Wireless, G Pro X Superlight (1 / 2), G305, G502 Wireless / X Plus, G703, G903, MX Master 2S / 3 / 3S, MX Anywhere 2S / 3 / 3S.
* **Keyboards:** G915, G715, MX Keys, K380, K780, Craft.

### 4. Wireless Gaming Headsets (2.4 GHz USB Dongle)
Powered by a built-in Holtek driver and **HeadsetControl v4.3.0** (50+ models supported):
* **Logitech:** G435 (built-in driver), G433, G522, G533, G535, G633, G635, G733, G930, G933, G935, G PRO X / X 2 / X 3 Wireless, ASTRO A20 X / A50.
* **HyperX:** Cloud II Wireless, Cloud 3, Cloud Alpha / Alpha 2 / Alpha S Wireless, Cloud Flight.
* **SteelSeries:** Arctis 1 / 7 / 7+ / 7P / 7X / 9 / Pro Wireless, Arctis Nova 3 / 5 / 7 / Pro / GameBuds.
* **Razer:** BlackShark V2 Pro, Barracuda / X / Pro, Kraken V3 Pro, Nari.
* **Corsair:** Virtuoso XT / SE, HS70 / HS80, Void Pro / Elite Wireless.
* **Other Brands:** Audeze Maxwell / Maxwell 2, Sony INZONE (Buds, H5, H9 II) / PULSE 3D, FIFINE HT6, MCHOSE (X9, V9 Pro), ROCCAT Elo 7.1 Air, Sennheiser GSP 370, EPOS H3PRO Hybrid, Poly / Plantronics Voyager, Jabra Evolve / Link.

---

## 🚀 Installation & Usage
1. Go to **[Releases](../../releases)** and download the latest **`BatteryWidget.exe`**.
2. Double-click to run .
3. Left-click and drag the widget to place it anywhere on your screen.
4. **Right-click** the widget to open the menu:
   * **Devices** — Toggle **Mouse**, **Headset**, or **Keyboard** visibility
   * **Refresh** — Force an immediate battery poll
   * **Autostart On/Off** — Toggle automatic startup with Windows
   * **Exit** — Close the widget

---

## 🛠️ Requesting Support for a New 2.4 GHz Device
If your 2.4 GHz wireless mouse or keyboard shows `--%`, open PowerShell with the dongle plugged in and run:
```powershell
Get-PnpDevice | Where-Object {$_.InstanceId -like 'BTHENUM*' -or $_.InstanceId -like 'HID\VID_*'} | Select-Object FriendlyName, InstanceId
```
Open an Issue with your device model and `VID_XXXX&PID_XXXX` string!

---

## 🙏 Credits & Acknowledgments
* [DsGrilo/G435-Battery-app](https://github.com) — Logitech G435 (`046D:0ADF`) receiver protocol
* [Sapd/HeadsetControl](https://github.com/Sapd/HeadsetControl) — Cross-platform wireless headset battery & control engine
