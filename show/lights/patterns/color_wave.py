"""A smooth rainbow wave that rolls through the strip like liquid silk."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class ColorWave(Pattern):
    @classmethod
    def get_id(cls):
        return 42

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(150):
            t = tick * 0.055
            for i in range(n):
                wave = 0.5 + 0.5 * math.sin(i * 0.055 - t + 1.8 * math.sin(i * 0.012 + t * 0.5))
                hue = (i / max(1, n) * 0.7 + t * 0.018 + 0.12 * math.sin(t + i * 0.02)) % 1.0
                set_pixel(strip, i, hsv(hue, 0.92, 0.24 + 0.76 * wave))
            frame(strip, 0.025)
