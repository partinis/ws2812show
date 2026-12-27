"""A continuous waterfall of cool blue light pours down the strip in silky streams."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Waterfall(Pattern):
    @classmethod
    def get_id(cls):
        return 77

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            for i in range(n):
                flow = (i * 0.22 - tick * 0.31)
                ribbons = max(0.0, math.sin(flow + math.sin(i * 0.08 + tick * 0.04) * 1.4)) ** 8
                foam = max(0.0, math.sin(flow * 2.8 + i * 0.17)) ** 18
                color = add((0, 10, 48), hsv(0.54, 0.78, ribbons * 0.65))
                color = add(color, (int(foam * 80), int(foam * 145), int(foam * 210)))
                set_pixel(strip, i, color)
            frame(strip, 0.025)
