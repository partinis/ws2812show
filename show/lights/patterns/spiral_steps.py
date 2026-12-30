"""A stepped rainbow spiral rotates in crisp pixel-like segments."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SpiralSteps(Pattern):
    @classmethod
    def get_id(cls):
        return 100

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            block = max(1, n // 24)
            for i in range(n):
                step = ((i // block) * 3 + tick) % 24
                level = 1.0 if (step % 4) < 2 else 0.16
                set_pixel(strip, i, hsv(step / 24 + tick * 0.003, 0.9, level))
            frame(strip, 0.03)
