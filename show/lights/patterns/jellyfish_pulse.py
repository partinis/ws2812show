"""Soft jellyfish bells pulse in translucent violet while their tentacles shimmer."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class JellyfishPulse(Pattern):
    @classmethod
    def get_id(cls):
        return 126

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            for i in range(n):
                x = i / max(1, n - 1)
                bell = max(0.0, math.sin(x * math.pi * 3 + tick * 0.12)) ** 5
                tentacle = max(0.0, math.sin(x * 29 - tick * 0.08)) ** 7 * 0.24
                set_pixel(strip, i, add(hsv(0.79, 0.68, bell * 0.86), hsv(0.53, 0.62, tentacle)))
            frame(strip, 0.035)
