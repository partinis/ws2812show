"""Iridescent peacock-feather eyes shimmer in teal, blue and emerald tones."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PeacockFan(Pattern):
    @classmethod
    def get_id(cls):
        return 129

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            for i in range(n):
                x = i / max(1, n - 1)
                feather = abs(math.sin(x * 9.5 + tick * 0.035))
                eye = max(0.0, 1 - abs(feather - 0.72) / 0.12)
                base = 0.18 + 0.48 * feather
                color = add(hsv(0.48 + 0.12 * feather, 0.85, base), hsv(0.68, 0.8, eye * 0.8))
                set_pixel(strip, i, color)
            frame(strip, 0.03)
