# Source: https://www.controleng.com/open-source-benefits-for-industrial-controllers/

# window_heater.py — runs on ESP32/Pico in the window frame
import machine, onewire, ds18x20, time

# --- Pins ---
DS_PIN   = 4
RELAY_PIN = 5

# --- Settings ---
TEMP_ON_C   = 2.0     # turn heater ON when temp drops below this
TEMP_OFF_C  = 5.0     # turn heater OFF when temp rises above this
MAX_ON_SEC  = 1800    # fail-safe: never stay on longer than 30 min
READ_EVERY  = 5       # seconds between reads
SENSOR_MIN  = -30.0   # sanity bounds — outside = sensor fault
SENSOR_MAX  = 60.0

# --- Setup ---
relay = machine.Pin(RELAY_PIN, machine.Pin.OUT, value=0)  # start OFF
ds = ds18x20.DS18X20(onewire.OneWire(machine.Pin(DS_PIN)))
roms = ds.scan()
if not roms:
    raise RuntimeError("No DS18B20 found")

heater_on = False
on_since = 0

def read_temp():
    ds.convert_temp()
    time.sleep_ms(750)
    return ds.read_temp(roms[0])

def heater(state: bool):
    global heater_on, on_since
    relay.value(1 if state else 0)
    heater_on = state
    on_since = time.time() if state else 0
    print("Heater", "ON" if state else "OFF")

print("Window heater controller started")

while True:
    try:
        t = read_temp()
    except Exception as e:
        print("Sensor error:", e)
        heater(False)          # fail safe: switch off
        time.sleep(READ_EVERY)
        continue

    # Sensor sanity check
    if not (SENSOR_MIN < t < SENSOR_MAX):
        print("Implausible temp:", t, "-> heater OFF")
        heater(False)
        time.sleep(READ_EVERY)
        continue

    print("Temp: {:.1f} C  Heater: {}".format(t, "ON" if heater_on else "OFF"))

    # Hysteresis control
    if not heater_on and t < TEMP_ON_C:
        heater(True)
    elif heater_on and t > TEMP_OFF_C:
        heater(False)

    # Fail-safe max-on time
    if heater_on and (time.time() - on_since) > MAX_ON_SEC:
        print("Max-on time reached -> forcing OFF")
        heater(False)

    time.sleep(READ_EVERY)