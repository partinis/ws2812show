"""An ethereal nebula of drifting violet, indigo and hot-pink clouds."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class Nebula(Pattern):
    @classmethod
    def get_id(cls):
        return 54

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(150):
            t = tick * 0.035
            for i in range(n):
                x = i / max(1, n - 1)
                cloud = (math.sin(x * 4.5 + t) + math.sin(x * 9.2 - t * 1.3) + math.cos(x * 2.3 + t * 0.5)) / 3
                stars = max(0.0, math.sin(x * 53 + tick * 0.12) - 0.97) * 18
                hue = 0.72 + 0.15 * cloud + 0.04 * math.sin(t + x * 10)
                value = max(0.05, min(1.0, 0.18 + 0.52 * (cloud + 1) / 2 + stars))
                set_pixel(strip, i, hsv(hue, 0.86, value))
            frame(strip, 0.03)
