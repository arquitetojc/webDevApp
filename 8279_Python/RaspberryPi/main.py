# First tests Raspberry pi Pico
# Running Python simple math calculations on the board

from machine import Pin
import time

led = Pin("LED", Pin.OUT)

print("Raspberry Pi Pico is running!")

while True:
    led.on()
    print("LED ON")
    time.sleep(0.5)

    led.off()
    print("LED OFF")
    time.sleep(0.5)