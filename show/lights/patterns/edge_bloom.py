"""Twin waves of light emerge from both ends and meet in a radiant center."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class EdgeBloom(Pattern):
    @classmethod
    def get_id(cls):
        return 86

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            travel = (tick * 1.25) % max(5, n * 1.15)
            for i in range(n):
                d = min(i, n - 1 - i)
                wave = max(0.0, 1.0 - abs(d - travel) / 4.0)
                base = 0.06 + 0.14 * math.sin(i * 0.08 + tick * 0.04) ** 2
                set_pixel(strip, i, hsv(0.48 + d / max(1, n) * 0.4, 0.78, max(base, wave)))
            frame(strip, 0.03)
