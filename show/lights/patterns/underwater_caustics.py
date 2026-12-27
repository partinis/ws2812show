"""Shimmering underwater caustic light patterns dance across a teal seabed."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class UnderwaterCaustics(Pattern):
    @classmethod
    def get_id(cls):
        return 76

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            t = tick * 0.09
            for i in range(n):
                x = i / max(1, n - 1)
                a = math.sin(x * 21 + t) + math.sin(x * 33 - t * 1.25)
                b = math.sin(x * 47 + t * 0.63)
                caustic = max(0.0, (a + b + 1.3) / 3.3) ** 5
                set_pixel(strip, i, add((0, 18, 38), hsv(0.50 + 0.035 * a, 0.65, caustic * 0.95)))
            frame(strip, 0.03)
