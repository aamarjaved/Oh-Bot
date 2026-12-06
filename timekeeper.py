import random
import time
from ohbot import ohbot

TALK_MINUTES = 1
HINT_AT = 30
WARN_AT = 10

def blink():
    ohbot.move(ohbot.LIDBLINK, 0, 10)
    ohbot.wait(0.2)
    ohbot.move(ohbot.LIDBLINK, 10, 10)

def nod():
    ohbot.move(ohbot.HEADNOD, 7, 4)
    ohbot.wait(0.5)
    ohbot.move(ohbot.HEADNOD, 4, 4)
    ohbot.wait(0.5)
    ohbot.move(ohbot.HEADNOD, 5, 4)

def look_around():
    ohbot.move(ohbot.HEADTURN, random.randint(3, 7), 2)
    ohbot.move(ohbot.EYETURN, random.randint(3, 7), 5)

def glance_at_speaker():
    ohbot.move(ohbot.HEADTURN, 2, 4)
    ohbot.wait(1)
    blink()
    ohbot.wait(1)
    ohbot.move(ohbot.HEADTURN, 5, 3)

def shake_head():
    for pos in (3, 7, 3, 7, 5):
        ohbot.move(ohbot.HEADTURN, pos, 6)
        ohbot.wait(0.35)

def half_time():
    print("HALF TIME!")
    glance_at_speaker()
    ohbot.say("Half time passed")
    ohbot.wait(2)

def interrupt():
    print("TIME IS UP!")
    for _ in range(3):
        ohbot.eyeColour(10, 0, 0)
        ohbot.wait(0.3)
        ohbot.eyeColour(0, 0, 0)
        ohbot.wait(0.3)
    ohbot.eyeColour(10, 0, 0)
    shake_head()
    ohbot.say("Time's up!")
    ohbot.wait(2)

def run_timer():
    ohbot.reset()
    ohbot.wait(1)
    ohbot.eyeColour(0, 10, 0)

    total_seconds = TALK_MINUTES * 60
    end_time = time.time() + total_seconds
    next_action = time.time() + 3
    phase = "normal"
    half_time_said = False

    while True:
        left = end_time - time.time()

        if left <= 0:
            interrupt()
            break

        # Half time: say it once
        if not half_time_said and left <= total_seconds / 2:
            half_time()
            half_time_said = True

        if left <= WARN_AT and phase != "warn":
            phase = "warn"
            ohbot.eyeColour(10, 0, 0)
            glance_at_speaker()
            nod()
        elif WARN_AT < left <= HINT_AT and phase == "normal":
            phase = "hint"
            ohbot.eyeColour(10, 6, 0)
            glance_at_speaker()

        if time.time() >= next_action:
            if phase == "normal":
                random.choice([blink, blink, look_around, nod])()
                next_action = time.time() + random.uniform(5, 10)
            elif phase == "hint":
                random.choice([blink, glance_at_speaker])()
                next_action = time.time() + random.uniform(4, 7)
            else:
                random.choice([glance_at_speaker, nod])()
                next_action = time.time() + random.uniform(3, 5)

        mins, secs = divmod(int(left), 60)
        print(f"{mins:02d}:{secs:02d}  ({phase})")
        time.sleep(1)

try:
    run_timer()
finally:
    ohbot.wait(1)
    ohbot.reset()
    ohbot.wait(1)
    ohbot.close()