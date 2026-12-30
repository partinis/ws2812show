"""A hot desert mirage shimmers in rippling sand gold, copper and distant sky blue."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class DesertMirage(Pattern):
    @classmethod
    def get_id(cls):
        return 134

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.07
            for i in range(n):
                x = i / max(1, n - 1)
                heat = 0.5 + 0.5 * math.sin(x * 13 + t + 0.6 * math.sin(x * 4 - t))
                hue = 0.08 + 0.48 * max(0.0, math.sin(x * 2.2 + t * 0.18)) ** 4
                set_pixel(strip, i, hsv(hue, 0.72, 0.18 + 0.82 * heat))
            frame(strip, 0.035)
