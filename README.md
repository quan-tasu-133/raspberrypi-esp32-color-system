Color System (Raspberry Pi + ESP32)

Introduction

This project is a simple robot system using Raspberry Pi and ESP32. The Raspberry Pi uses a camera to detect colors and sends signals to ESP32 to control different actions.

---

How it works

- Raspberry Pi captures images using a camera
- The image is processed with OpenCV (HSV color detection)
- Based on detected color, a signal is sent via UART:
  - "R" → stop motor
  - "B" → run motor
  - "Y" → play music
  - "P" → display "Happy Birthday to you !!" on LCD
- ESP32 receives the signal and executes the action

---

Project structure

RAS-PI-5/
│
├── esp32/
│   └── action.ino
│
├── raspi5/
│   ├── measure_value.py
│   └── signal.py
│
└── README.md

---

Technologies used

- Python (OpenCV, Picamera2)
- ESP32 (Arduino)
- UART communication

---

Hardware

- Raspberry Pi 5
- ESP32
- Camera module
- Motor + driver
- Speaker + amplifier
- LCD (I2C)

---

How to run

Raspberry Pi

Run color detection:

python3 raspi5/signal.py

(Optional) Measure HSV values:

python3 raspi5/measure_value.py

ESP32

Upload "esp32/action.ino" using Arduino IDE.

---

Notes

- HSV values need to be adjusted depending on lighting conditions
- Make sure UART baud rate is set to 115200 on both sides
- Use the measure script before setting color thresholds

---

Author

Quan Nguyen
