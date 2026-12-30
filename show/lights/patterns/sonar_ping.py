"""A sonar ping radiates outward with a bright echo ring and deep-sea background."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SonarPing(Pattern):
    @classmethod
    def get_id(cls):
        return 117

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            radius = (tick * 1.7) % max(5, n * 1.1)
            for i in range(n):
                d = abs(i - (n - 1) / 2)
                ring = max(0.0, 1 - abs(d - radius) / 2.7)
                base = 0.035 + 0.12 * math.exp(-d / max(1, n * 0.35))
                set_pixel(strip, i, add((0, 12, 24), hsv(0.51, 0.68, min(1, base + ring))))
            frame(strip, 0.03)
