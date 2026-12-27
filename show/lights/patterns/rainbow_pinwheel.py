"""A rapidly rotating rainbow phase creates a vivid pinwheel-like color sweep."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RainbowPinwheel(Pattern):
    @classmethod
    def get_id(cls):
        return 81

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(140):
            t = tick * 0.055
            for i in range(n):
                x = i / max(1, n - 1)
                hue = (x * 1.7 + math.sin(x * 6.28 + t) * 0.18 + t * 0.12) % 1.0
                value = 0.62 + 0.38 * (0.5 + 0.5 * math.sin(x * 25 - t * 2))
                set_pixel(strip, i, hsv(hue, 0.92, value))
            frame(strip, 0.025)
