"""Symmetrical butterfly-wing colors open and close in a gentle fluttering rhythm."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ButterflyFlutter(Pattern):
    @classmethod
    def get_id(cls):
        return 128

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        center = (n - 1) / 2
        for tick in range(100):
            opening = 0.15 + 0.85 * abs(math.sin(tick * 0.09))
            for i in range(n):
                d = abs(i - center) / max(1, center)
                wing = max(0.0, 1 - abs(d - opening * 0.62) / 0.32)
                eye = max(0.0, 1 - abs(d - opening * 0.34) / 0.08)
                color = add(hsv(0.78 + d * 0.18, 0.82, wing * 0.75), hsv(0.14, 0.65, eye))
                set_pixel(strip, i, color)
            frame(strip, 0.04)
