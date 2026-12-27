"""Three offset rainbow runners leave short saturated color trails."""
from .pattern import Pattern
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class RainbowChase(Pattern):
    @classmethod
    def get_id(cls):
        return 41

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        tail = max(5, n // 22)
        for tick in range(150):
            for i in range(n):
                color = BLACK
                for runner in range(3):
                    head = (tick * 2 + runner * n // 3) % n
                    d = (head - i) % n
                    if d < tail:
                        color = hsv(runner / 3 + tick * 0.006 + d * 0.01, 1, max((1 - d / tail) ** 1.5, 0.02))
                        break
                set_pixel(strip, i, color)
            frame(strip, 0.025)
