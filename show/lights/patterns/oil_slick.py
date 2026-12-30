"""Iridescent oil-slick colors slide over one another in shifting metallic rainbow bands."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class OilSlick(Pattern):
    @classmethod
    def get_id(cls):
        return 135

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.055
            for i in range(n):
                x = i / max(1, n - 1)
                phase = x * 9 + math.sin(x * 4 - t) * 2 + t
                hue = (0.78 + 0.18 * math.sin(phase) + 0.1 * math.sin(phase * 2.7)) % 1
                value = 0.42 + 0.58 * (0.5 + 0.5 * math.sin(phase * 1.4 + t))
                set_pixel(strip, i, hsv(hue, 0.8, value))
            frame(strip, 0.03)
