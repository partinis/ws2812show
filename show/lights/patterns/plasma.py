"""A vivid, continuously morphing plasma field."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class Plasma(Pattern):
    @classmethod
    def get_id(cls):
        return 29

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(120):
            t = tick * 0.065
            for i in range(n):
                x = i / max(1, n - 1)
                v = (math.sin(x * 11 + t) + math.sin(x * 5 - t * 1.7) + math.sin((x * 8 + t) * 0.7)) / 3
                hue = (0.58 + v * 0.28 + 0.08 * math.sin(t * 0.4)) % 1.0
                set_pixel(strip, i, hsv(hue, 0.95, 0.24 + 0.76 * (v + 1) / 2))
            frame(strip, 0.025)
