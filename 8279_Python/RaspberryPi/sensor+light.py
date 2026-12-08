"""
Written by: Jose-Claudio
Date: 07 Dec 2026

CST8279 | Learning Practices

MicroPython browser-controlled exercise
"""

import network
import socket
import time
from machine import Pin, ADC

# ====================== WiFi ======================
ssid = "NETWORK_NAME"
password = "PASSWORD"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

print("Connecting to WiFi...", end="")
while not wlan.isconnected():
    print(".", end="")
    time.sleep(0.5)

ip = wlan.ifconfig()[0]
print(f"\nConnected! Open → http://{ip}:8080")

# ====================== Hardware ======================
led = Pin("LED", Pin.OUT)
led_state = False

temp_sensor = ADC(4)

def read_temperature():
    reading = temp_sensor.read_u16() * 3.3 / 65535
    temp = 27 - (reading - 0.706) / 0.001721
    return temp

# ====================== Web page ======================
def web_page():
    temp = read_temperature()
    state = "ON" if led_state else "OFF"
    
    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Pico 2 W Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta http-equiv="refresh" content="5">
    <style>
        body {{
            font-family: Arial, sans-serif;
            text-align: center;
            margin-top: 40px;
            background-color: #f4f4f4;
        }}
        .card {{
            background: white;
            display: inline-block;
            padding: 30px 50px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }}
        h1 {{ margin-bottom: 10px; }}
        .temp {{
            font-size: 48px;
            font-weight: bold;
            color: #2196F3;
            margin: 20px 0;
        }}
        .btn {{
            padding: 14px 32px;
            font-size: 18px;
            margin: 8px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            color: white;
        }}
        .on  {{ background-color: #4CAF50; }}
        .off {{ background-color: #f44336; }}
        .status {{
            font-size: 20px;
            margin-top: 15px;
        }}
    </style>
</head>
<body>
    <div class="card">
        <h1>Pico 2 W Dashboard</h1>
        
        <div class="temp">{temp:.1f} &#8451</div>
        <p>Internal Temperature</p>
        
        <div class="status">LED is currently: <strong>{state}</strong></div>
        
        <p>
            <a href="/?led=on"><button class="btn on">Turn LED ON</button></a>
            <a href="/?led=off"><button class="btn off">Turn LED OFF</button></a>
        </p>
        
        <p style="color: #888; font-size: 14px;">Page refreshes every 5 seconds</p>
    </div>
</body>
</html>
"""
    return html

# ====================== Server ======================
addr = socket.getaddrinfo("0.0.0.0", 8080)[0][-1]
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(addr)
s.listen(1)

print("Web server running on port 8080...")

while True:
    try:
        cl, addr = s.accept()
        print("Client connected from", addr)

        request = cl.recv(1024).decode()
        print(request.split("\r\n")[0])

        # Handle LED commands
        if "/?led=on" in request:
            led.on()
            led_state = True
        elif "/?led=off" in request:
            led.off()
            led_state = False

        response = web_page()

        cl.send("HTTP/1.0 200 OK\r\n")
        cl.send("Content-type: text/html\r\n")
        cl.send("Connection: close\r\n\r\n")
        cl.send(response)
        cl.close()

    except Exception as e:
        print("Error:", e)