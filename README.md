# ESP32-Based Smart Home Monitoring & Alert System

##  Project Overview

This project implements a smart home automation and security system using an ESP32 IoT controller. The system is designed with two distinct operational modes to provide both passive convenience and active protection. It features a lightweight web UI running directly on the ESP32 in Access Point (AP) mode, providing real-time monitoring and control without the need for an external internet connection.

###  Key Features

* **Dual-Mode Operation:**
    * **Normal Mode:** Features automatic light control utilizing an LDR and provides real-time environmental monitoring via a DHT11 sensor.
    * **Alert Mode:** Features motion-based intrusion detection using a PIR sensor. It triggers an active buzzer alarm and sends alerts to the local web dashboard.
* **Local Web Dashboard:** An HTML/CSS/JS dashboard that uses real-time polling (1s intervals) to update sensor readings and control the system.
* **Edge Computing:** The ESP32 processes sensor data locally to make immediate decisions (like turning the light ON/OFF or sounding the buzzer) without waiting for cloud latency.

##  Hardware Components & Circuit Diagram

* **ESP32 Development Board:** Acts as the main processing hub, executing the dual-mode logic and hosting the web server.
* **LDR (Light Dependent Resistor):** Measures ambient brightness for intelligent light control. Paired with a 10kΩ resistor to form a voltage divider.
* **DHT11 Sensor:** Provides environmental data, specifically temperature (°C) and relative humidity (%).
* **PIR Motion Sensor:** Detects motion based on changes in infrared radiation to trigger the Alert Mode response.
* **1-Channel 5V Relay Module:** Controls the ON/OFF state of the main light appliance (high-voltage AC load).
* **Active Buzzer:** Provides an immediate, local audible alarm when motion is detected in Alert Mode.

###  Circuit Diagram

![Hardware Block Diagram](Block_Diagram.png)

### 📍 Pin Configuration

* **LDR_PIN:** GPIO 34
* **DHT_PIN:** GPIO 4
* **RELAY_PIN:** GPIO 5
* **PIR_PIN:** GPIO 13
* **BUZZER_PIN:** GPIO 12

##  Software Stack

* **Backend:** MicroPython (`esp.py`) utilizing `_thread` for simultaneous sensor reading and HTTP server hosting.
* **Frontend:** HTML, CSS, and Vanilla JavaScript (`index.html`) using the Fetch API for asynchronous data updates.
* **Communication:** Wi-Fi in AP (Access Point) Mode.

##  Setup & Installation

1.  **Flash MicroPython:** Ensure your ESP32 is flashed with the latest MicroPython firmware.
2.  **Upload Files:** Use a tool like Thonny or ampy to upload `esp.py` (you may want to rename this to `main.py` so it runs on boot) and `index.html` to the ESP32 root directory.
3.  **Power On:** Connect the components according to the pin configuration and power up the ESP32.
4.  **Connect to Network:** Connect your computer or smartphone to the ESP32's Access Point:
    * **SSID:** `ESP32-IOT`
    * **Password:** `12345678`
5.  **Access Dashboard:** Open a web browser and navigate to the AP IP address printed in the console (default is usually `192.168.4.1`).



##  Future Scope

* **Add WebSockets:** To achieve instant real-time updates instead of 1s polling.
* **Cloud Connectivity:** Add MQTT to work with AWS IoT, HiveMQ, or AdafruitIO.
* **Database Logging:** Store temperature, humidity, and LDR readings over time.
* **Smartphone App:** Develop a dedicated app using Flutter or React Native.

##  Demo Video

Watch the working demonstration of the project here: [Google Drive Video Link](https://drive.google.com/file/d/18TC6ubSPLnBjkV87MzJ2SOT_Vv1I4bZk/view?usp=sharing)