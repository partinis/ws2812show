"""Cyan, magenta and yellow color fields overlap in a vivid subtractive-style blend."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CmyBlend(Pattern):
    @classmethod
    def get_id(cls):
        return 110

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.06
            for i in range(n):
                x = i / max(1, n - 1)
                c = max(0.0, math.sin(x * 7 + t))
                m = max(0.0, math.sin(x * 7 - t * 0.83 + 2.1))
                y = max(0.0, math.sin(x * 7 + t * 0.61 + 4.2))
                set_pixel(strip, i, (int(255 * (1 - c) * y), int(255 * (1 - m) * y), int(255 * (1 - y) * c)))
            frame(strip, 0.03)
