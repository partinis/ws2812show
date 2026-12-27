"""Flowing northern-lights curtains in teal, green and violet."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class Aurora(Pattern):
    @classmethod
    def get_id(cls):
        return 28

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(120):
            t = tick * 0.075
            for i in range(n):
                x = i / max(1, n - 1)
                curtain = (math.sin(x * 13.0 + t) + math.sin(x * 7.0 - t * 0.7 + 1.3)) / 2.0
                shimmer = max(0.0, (curtain + 0.35) / 1.35)
                hue = 0.36 + 0.16 * math.sin(x * 5.0 - t * 0.45) + 0.08 * math.sin(t + x * 17.0)
                value = 0.04 + 0.72 * shimmer ** 1.7
                set_pixel(strip, i, hsv(hue, 0.88, value))
            frame(strip, 0.025)
