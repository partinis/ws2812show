"""Independent color blocks flash in a lively mosaic of synchronized and random strobes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class StrobeMosaic(Pattern):
    @classmethod
    def get_id(cls):
        return 106

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        blocks = max(4, min(18, n // 5))
        for tick in range(90):
            phases = [(tick // random.choice((2, 3, 4, 6)) + j * 3) % 5 for j in range(blocks)]
            for i in range(n):
                j = min(blocks - 1, i * blocks // n)
                on = phases[j] in (0, 1)
                color = hsv(j / blocks + tick * 0.003, 0.92, 1.0 if on else 0.015)
                set_pixel(strip, i, color)
            frame(strip, 0.035)
