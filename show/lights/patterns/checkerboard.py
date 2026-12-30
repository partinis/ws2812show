"""A moving two-tone checkerboard snaps through colorful alternating LED tiles."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Checkerboard(Pattern):
    @classmethod
    def get_id(cls):
        return 98

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(90):
            tile = max(1, n // 20)
            for i in range(n):
                cell = (i // tile + tick // 2) % 2
                hue = (0.02 + (i // tile) * 0.075 + tick * 0.002) % 1.0
                color = hsv(hue, 0.88, 1.0 if cell == 0 else 0.11)
                set_pixel(strip, i, color)
            frame(strip, 0.025)
