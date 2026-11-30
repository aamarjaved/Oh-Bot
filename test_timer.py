from machine import Pin
import time
from timer import TalkTimer

led = Pin("LED", Pin.OUT)
t = TalkTimer(minutes=1, hint_at=30, warn_at=10)
t.start()

last_phase = None
speed = {"normal": 1.0, "hint": 0.5, "warn": 0.15}

while True:
    p = t.phase()
    if p != last_phase:
        print("--- Phase:", p, "---")
        last_phase = p

    if p == "timeup":
        led.on()
        print("TIME IS UP!")
        break

    print(t.text())
    led.toggle()
    time.sleep(speed[p])