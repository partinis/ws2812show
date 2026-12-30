"""Optical moire bands slide against each other to create hypnotic interference patterns."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Moire(Pattern):
    @classmethod
    def get_id(cls):
        return 101

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.09
            for i in range(n):
                a = math.sin(i * 0.39 + t)
                b = math.sin(i * 0.43 - t * 1.13)
                interference = (a - b) * 0.5 + 0.5
                set_pixel(strip, i, hsv(0.72 + 0.24 * interference, 0.82, 0.08 + 0.92 * interference ** 3))
            frame(strip, 0.03)
