"""A staircase of individually glowing rainbow steps climbs and descends in waves."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SpectralSteps(Pattern):
    @classmethod
    def get_id(cls):
        return 145

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            unit = max(1, n // 15)
            for i in range(n):
                step = i // unit
                phase = (step - tick // 3) % 10
                level = 0.18 + 0.82 * (phase / 9)
                set_pixel(strip, i, hsv(step / 10 + tick * 0.002, 0.88, level))
            frame(strip, 0.035)
