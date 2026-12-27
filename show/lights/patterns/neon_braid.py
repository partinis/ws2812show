"""Three neon ribbons weave around one another in a smooth moving braid."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class NeonBraid(Pattern):
    @classmethod
    def get_id(cls):
        return 60

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            t = tick * 0.11
            for i in range(n):
                x = i / max(1, n - 1)
                a = (math.sin(x * 13 + t) + 1) / 2
                b = (math.sin(x * 13 - t * 0.82 + 2.1) + 1) / 2
                c = (math.sin(x * 13 + t * 0.65 + 4.2) + 1) / 2
                color = add(add(hsv(0.52, 0.9, a ** 4), hsv(0.82, 0.9, b ** 4)), hsv(0.13, 0.9, c ** 4))
                set_pixel(strip, i, color)
            frame(strip, 0.025)
