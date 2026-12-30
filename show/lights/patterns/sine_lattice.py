"""Interlocking standing waves form a shifting lattice of luminous color nodes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SineLattice(Pattern):
    @classmethod
    def get_id(cls):
        return 102

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.075
            for i in range(n):
                x = i / max(1, n - 1)
                a = math.sin(x * 14 + t)
                b = math.sin(x * 23 - t * 1.23 + 1.4)
                node = max(0.0, a * b) ** 2
                set_pixel(strip, i, hsv(0.49 + 0.26 * math.sin(t + x * 4), 0.88, 0.04 + node * 0.96))
            frame(strip, 0.03)
