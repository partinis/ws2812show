"""Tiny atomic electrons orbit a luminous nucleus in intersecting colored rings."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class AtomOrbit(Pattern):
    @classmethod
    def get_id(cls):
        return 139

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        center = (n - 1) / 2
        for tick in range(100):
            for i in range(n): set_pixel(strip, i, (0, 0, 8))
            for k, speed in enumerate((0.13, -0.095, 0.072)):
                radius = n * (0.18 + 0.1 * k)
                pos = center + radius * math.sin(tick * speed + k * 2.1)
                p = int(round(pos))
                set_pixel(strip, p, add(strip[p] if hasattr(strip, '__getitem__') else (0,0,0), hsv((0.52 + 0.18 * k), 0.7, 1)))
                for off in (-1, 1):
                    q = p + off
                    if 0 <= q < n: set_pixel(strip, q, scale(hsv(0.52 + 0.18 * k, 0.75, 1), 0.2))
            set_pixel(strip, int(center), (255, 255, 255))
            frame(strip, 0.035)
