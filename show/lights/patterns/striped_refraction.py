"""Prismatic stripes compress, stretch and refract like light passing through glass."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class StripedRefraction(Pattern):
    @classmethod
    def get_id(cls):
        return 83

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            t = tick * 0.07
            for i in range(n):
                x = i / max(1, n - 1)
                warped = x + 0.09 * math.sin(x * 12 + t) + 0.035 * math.sin(x * 31 - t * 1.3)
                stripe = (math.sin(warped * 58) + 1) / 2
                value = 0.18 + 0.82 * stripe ** 2
                set_pixel(strip, i, hsv((warped * 0.8 + t * 0.018) % 1.0, 0.78, value))
            frame(strip, 0.03)
