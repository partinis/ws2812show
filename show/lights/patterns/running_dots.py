"""A string of multicolored runner dots races along a dark background with soft echoes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RunningDots(Pattern):
    @classmethod
    def get_id(cls):
        return 87

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(140):
            for i in range(n): set_pixel(strip, i, (0, 0, 0))
            spacing = max(4, n // 8)
            for j in range(8):
                p = (tick * 2 + j * spacing) % n
                color = hsv(j / 8 + tick * 0.002, 0.9, 1.0)
                for off, amount in ((-1, 0.18), (0, 1.0), (1, 0.18)):
                    set_pixel(strip, p + off, add((0, 0, 0), scale(color, amount)))
            frame(strip, 0.025)
