# Hi, I'm R. Vignesh

**Electronics & Communication Engineering student · Embedded Systems · IoT · Edge AI**

I'm a third-year B.E. ECE student at **KPR Institute of Engineering and Technology, Coimbatore**. I build hardware–software systems that sense the real world and act on it: sensor networks, microcontroller firmware, long-range wireless links and on-device machine learning, mostly for agriculture and industrial monitoring.

- 🔭 Currently building **CropShield AI**, a portable soil-intelligence system on a RISC-V board
- 🌱 Learning STM32, RISC-V architecture, TinyML and Industrial IoT
- 🤝 Open to internships and collaborations in embedded systems, firmware and IoT
- 📫 Reach me at [rvigneshram21@gmail.com](mailto:rvigneshram21@gmail.com)

---

## Tech stack

**Languages**
![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white)
![Embedded C](https://img.shields.io/badge/Embedded_C-555555?style=flat-square&logo=c&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Verilog](https://img.shields.io/badge/Verilog_HDL-8B0000?style=flat-square)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)

**Microcontrollers & boards**
![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00878F?style=flat-square&logo=arduino&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-A22846?style=flat-square&logo=raspberrypi&logoColor=white)
![STM32](https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white)
![RISC-V](https://img.shields.io/badge/RISC--V-283272?style=flat-square&logo=riscv&logoColor=white)
![Seeed XIAO](https://img.shields.io/badge/Seeed_XIAO-2E7D32?style=flat-square)

**Communication & IoT**
![LoRa](https://img.shields.io/badge/LoRa_SX1278-1E88E5?style=flat-square)
![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat-square&logo=mqtt&logoColor=white)
![ESP-NOW](https://img.shields.io/badge/ESP--NOW-E7352C?style=flat-square)
![Modbus](https://img.shields.io/badge/Modbus_RTU_/_RS485-455A64?style=flat-square)
![Protocols](https://img.shields.io/badge/UART_·_I2C_·_SPI-607D8B?style=flat-square)
![Blynk](https://img.shields.io/badge/Blynk_IoT-23C48E?style=flat-square)

**AI / ML**
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Edge Impulse](https://img.shields.io/badge/Edge_Impulse_/_TinyML-3B47C2?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

**Tools**
![PlatformIO](https://img.shields.io/badge/PlatformIO-F5822A?style=flat-square&logo=platformio&logoColor=white)
![Arduino IDE](https://img.shields.io/badge/Arduino_IDE-00979D?style=flat-square&logo=arduino&logoColor=white)
![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white)
![KiCad](https://img.shields.io/badge/KiCad-314CB0?style=flat-square&logo=kicad&logoColor=white)
![EasyEDA](https://img.shields.io/badge/EasyEDA-1765F5?style=flat-square)
![Vivado](https://img.shields.io/badge/Vivado-E01F27?style=flat-square&logo=amd&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

---

## Featured projects

### 🌾 CropShield AI: Smart Agriculture Intelligence System
*IoT · AI · RISC-V*

A portable, modular soil-intelligence system that gives farmers zone-wise soil readings and actionable insights, designed to work offline in the field.
- Designed the sensor-integration architecture: NPK, soil moisture, temperature, humidity and light sensing
- Brought up the NPK soil sensor over **RS485 / Modbus RTU**
- Explored camera-based crop monitoring and on-device measurement validation

`VEGA ARIES V2 (RISC-V)` `NPK sensor` `RS485` `Modbus RTU` `Embedded C`

### 🛗 [AeroShaft: Elevator Predictive-Maintenance Prototype](https://github.com/rvigneshram21-glitch/aeroshaft)
*Embedded AI · Industrial IoT*

An ESP32-S3 condition-monitoring node that watches an elevator drive for early signs of wear and faults.
- Fuses vibration (MPU6050), sound, motor current and temperature readings on the device
- FFT-based acoustic analysis and a small on-device neural network that classifies machine sounds
- Built-in web dashboard with live readings, maintenance alerts and fault history

`ESP32-S3` `PlatformIO` `FFT` `TinyML` `scikit-learn` `Web dashboard`

### 💧 LoRa-Based Smart Irrigation System
*Industrial IoT · Wireless Sensor Networks*

A distributed irrigation controller where low-power field nodes report soil and rain conditions over LoRa and drive solenoid valves.
- Designed the multi-node architecture with automatic valve control and manual motor override
- Planned for low-power operation and outdoor reliability

`LoRa SX1278` `STM32` `Soil moisture & rain sensors` `Solenoid valves` `Embedded C`

### 🌦️ Climate-Based Crop Disease Risk Prediction
*Machine Learning · Climate Analytics*

A web app that estimates crop-disease risk for any location from live weather data and shows it on a map.
- Random Forest risk classifier trained on climate parameters
- Live weather from the Open-Meteo API, map view with Leaflet / OpenStreetMap, charts with Chart.js

`Python` `scikit-learn` `Flask` `Open-Meteo API` `Leaflet` `Chart.js`

### ⛰️ IoT Landslide Early-Warning System
*Environmental Monitoring · Disaster Management*

A sensor network concept that monitors ground and weather conditions in real time and raises early warnings when risk rises.

`IoT` `Environmental sensors` `Wireless communication`

<details>
<summary><b>Academic mini-projects</b></summary>

- **Li-Fi Communication System**: data transmission over visible light using LED transmitters and photodetector receivers
- **Binary Storage Device**: a digital-logic circuit that stores and displays binary data using logic gates

</details>

---

## Experience

**IoT Intern, Innov8 Edutech Solutions, Coimbatore** · *Dec 2025 – Jan 2026*
Microcontroller programming, sensor interfacing and end-to-end IoT application development.

## Achievements

- 🥇 **1st Prize, Script Hack**
- 🏅 **Special Category Award**
- 🚀 Project panel review and technical evaluation at **Innovosence**
- 🏢 Technical visit to **DRDO**

## Education

**B.E. Electronics and Communication Engineering**, KPR Institute of Engineering and Technology, Coimbatore
*2024 – 2028 (3rd year) · CGPA 8.26 (up to 4th semester)*

---

<p align="center"><i>Build. Experiment. Innovate. Learn.</i></p>
