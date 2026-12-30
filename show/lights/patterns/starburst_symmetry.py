"""A symmetrical starburst repeatedly expands into sharp rays of bright spectral light."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class StarburstSymmetry(Pattern):
    @classmethod
    def get_id(cls):
        return 142

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        center = (n - 1) / 2
        for tick in range(100):
            radius = (tick * 1.75) % max(4, n * 0.6)
            for i in range(n):
                d = abs(i - center)
                ray = max(0.0, 1 - abs(d - radius) / 2.5)
                core = max(0.0, 1 - d / max(1, n * 0.08)) * 0.25
                set_pixel(strip, i, hsv(0.02 + radius / max(1, n) * 0.7, 0.75, max(ray, core)))
            frame(strip, 0.03)
