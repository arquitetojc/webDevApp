# MicroPython exercises

This project explores the use of embedded Python (MicroPython) on a Raspberry Pi Pico 2 W to create a simple temperature-controlled heating system.

## Project Overview

This exercise investigates how low-cost microcontrollers can perform real-world automation tasks commonly found in:

- Smart home applications
- Environmental monitoring

The project also serves as a foundation for future experimentation involving:

- MQTT communication
- Industrial data collection
- Local AI-assisted decision systems
- Integration with AVEVA PI System

| Name                      | Description                                                          | Purpose             |
| ------------------------- | --------------------------------------------------------------------- | ------------------- |
| [micropython.py](https://github.com/arquitetojc/webDevApp/blob/main/8279_Python/RaspberryPi/micropython.py)                    | The system reads temperature values from a DS18B20 sensor connected to the Raspberry Pi Pico 2 W. Based on a criteria, it prevents rapid switching of the relay when the temperature fluctuates near the threshold limits. | Final project   |
| [sensor+light.py](https://github.com/arquitetojc/webDevApp/blob/main/8279_Python/RaspberryPi/sensor%2Blight.py)                    | Initial exercise to control a LED from a browser from the pico board. | Initial exercise   |
| [mail.py](https://github.com/arquitetojc/webDevApp/blob/main/8279_Python/RaspberryPi/main.py)                    | Setup actuvities on PyCharm to reset the board and install MicroPython. Running a math calculation on the board successfully. | Initial setup   |

## What is Raspberry PI

The Raspberry Pi Pico 2 W is a low-cost microcontroller board developed by the Raspberry Pi Foundation. It is designed for embedded control, IoT projects, industrial prototyping, and educational applications. The board supports MicroPython, making it suitable for rapid hardware and software development.

## Technical Details

- **Language**: Python 3.14.5
- **IDE**: PyCharm  
- **Operating System**: macOS
- **Equipment**: Raspberry Pi Pico 2W  
- **Core Libraries**:
  - `machine` – reading components of a raspberry pi pico 2W
  - Built-in I/O libraries – for reading temperature and controling LED

## References

- Control Engineering. (2020, May 4). Open-source benefits for industrial controllers. https://www.controleng.com/open-source-benefits-for-industrial-controllers/
- Flinders, M., & Smalley, I. (2026, August 27). What is the Internet of Things (IoT)? IBM. https://www.ibm.com/think/topics/internet-of-things
- HiveMQ Team. (2026, February 19). MQTT tutorial: An easy guide to getting started with MQTT. HiveMQ. https://www.hivemq.com/blog/how-to-get-started-with-mqtt/
- Raspberry Pi Ltd. (n.d.). MicroPython. Raspberry Pi Documentation. https://www.raspberrypi.com/documentation/microcontrollers/micropython.html