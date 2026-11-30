import time

class TalkTimer:
    def __init__(self, minutes=10, hint_at=120, warn_at=30):
        self.hint_at = hint_at      # seconds left when hints start
        self.warn_at = warn_at      # seconds left when warnings start
        self.set_minutes(minutes)

    def set_minutes(self, minutes):
        self.total = minutes * 60
        self.paused_left = self.total
        self.running = False

    def start(self):
        self.end = time.ticks_add(time.ticks_ms(), int(self.paused_left * 1000))
        self.running = True

    def pause(self):
        self.paused_left = self.left()
        self.running = False

    def reset(self):
        self.paused_left = self.total
        self.running = False

    def left(self):
        if not self.running:
            return self.paused_left
        return max(0, time.ticks_diff(self.end, time.ticks_ms()) / 1000)

    def phase(self):
        l = self.left()
        if l <= 0:
            return "timeup"
        if not self.running:
            return "ready" if l == self.total else "paused"
        if l <= self.warn_at:
            return "warn"
        if l <= self.hint_at:
            return "hint"
        return "normal"

    def text(self):
        l = int(self.left() + 0.99)
        return "{:02d}:{:02d}".format(l // 60, l % 60)