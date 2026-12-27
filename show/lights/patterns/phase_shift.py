"""Three out-of-phase color waves slide through one another to create shifting interference hues."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PhaseShift(Pattern):
    @classmethod
    def get_id(cls):
        return 97

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(140):
            t = tick * 0.065
            for i in range(n):
                x = i / max(1, n - 1)
                r = (math.sin(x * 12 + t) + 1) / 2
                g = (math.sin(x * 12 - t * 1.13 + 2.1) + 1) / 2
                b = (math.sin(x * 12 + t * 0.83 + 4.2) + 1) / 2
                set_pixel(strip, i, (int(255 * r ** 2), int(255 * g ** 2), int(255 * b ** 2)))
            frame(strip, 0.025)
