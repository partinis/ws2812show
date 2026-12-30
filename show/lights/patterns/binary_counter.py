"""A glowing binary counter marches through an animated sequence of bit patterns."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BinaryCounter(Pattern):
    @classmethod
    def get_id(cls):
        return 115

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            value = tick * 13 + (tick // 7) * 5
            for i in range(n):
                bit = (value >> (i % 16)) & 1
                level = 0.95 if bit else 0.025
                set_pixel(strip, i, hsv(0.34 + (i % 16) * 0.018, 0.78, level))
            frame(strip, 0.04)
