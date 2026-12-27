"""A moving sunset ribbon blends magenta, coral, amber and violet."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class SunsetGradient(Pattern):
    @classmethod
    def get_id(cls):
        return 48

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(150):
            for i in range(n):
                x = i / max(1, n - 1)
                hue = (0.96 - 0.2 * x + 0.025 * math.sin(tick * 0.04 + x * 8)) % 1.0
                sat = 0.78 + 0.2 * (0.5 + 0.5 * math.sin(x * 12 - tick * 0.04))
                val = 0.62 + 0.38 * (0.5 + 0.5 * math.sin(x * 5 + tick * 0.035))
                set_pixel(strip, i, hsv(hue, sat, val))
            frame(strip, 0.03)
