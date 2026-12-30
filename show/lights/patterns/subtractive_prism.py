"""Layered color filters slide over one another to create rich subtractive color transitions."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SubtractivePrism(Pattern):
    @classmethod
    def get_id(cls):
        return 111

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.07
            for i in range(n):
                x = i / max(1, n - 1)
                r = 0.5 + 0.5 * math.sin(x * 8 + t)
                g = 0.5 + 0.5 * math.sin(x * 8 - t * 1.1 + 2.1)
                b = 0.5 + 0.5 * math.sin(x * 8 + t * 0.8 + 4.2)
                set_pixel(strip, i, (int(255 * r * (1 - g * 0.55)), int(255 * g * (1 - b * 0.55)), int(255 * b * (1 - r * 0.55))))
            frame(strip, 0.03)
