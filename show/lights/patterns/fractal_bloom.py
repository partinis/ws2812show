"""Layered oscillating harmonics form a richly colored fractal-like bloom."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class FractalBloom(Pattern):
    @classmethod
    def get_id(cls):
        return 68

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            t = tick * 0.07
            for i in range(n):
                x = i / max(1, n - 1)
                wave = math.sin(x * 6.28 + t) * math.sin(x * 18.84 - t * 1.31) * math.sin(x * 31.4 + t * 0.67)
                bloom = (0.5 + 0.5 * wave) ** 2.4
                hue = 0.72 + 0.23 * math.sin(x * 8 + t * 0.4)
                set_pixel(strip, i, hsv(hue, 0.82, 0.04 + 0.96 * bloom))
            frame(strip, 0.03)
