"""An elegant monochrome gradient breathes gently with a slow, cinematic glow."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class MonochromeBreath(Pattern):
    @classmethod
    def get_id(cls):
        return 108

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            breath = 0.08 + 0.92 * (0.5 + 0.5 * math.sin(tick * 0.055)) ** 2
            for i in range(n):
                ramp = 0.58 + 0.42 * (i / max(1, n - 1))
                set_pixel(strip, i, scale((115, 190, 255), breath * ramp))
            frame(strip, 0.04)
