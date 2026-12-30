"""Icy frost branches grow, sparkle and recede in delicate crystalline blue-white patterns."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class FrostGrowth(Pattern):
    @classmethod
    def get_id(cls):
        return 132

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            growth = 0.5 + 0.5 * math.sin(tick * 0.055)
            for i in range(n):
                branch = abs(math.sin(i * 0.21) * math.sin(i * 0.057 + 1.2))
                tip = max(0.0, 1 - abs(branch - growth) / 0.1)
                sparkle = max(0.0, math.sin(i * 0.87 + tick * 0.15)) ** 18
                set_pixel(strip, i, add((0, 20, 48), hsv(0.54, 0.34, tip * 0.85 + sparkle * 0.7)))
            frame(strip, 0.04)
