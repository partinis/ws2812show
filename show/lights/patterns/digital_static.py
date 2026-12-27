"""A lively burst of chromatic television static with occasional horizontal data bands."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class DigitalStatic(Pattern):
    @classmethod
    def get_id(cls):
        return 71

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(120):
            band = random.randrange(n)
            band_width = random.randint(1, max(2, n // 9))
            hue_base = random.random()
            for i in range(n):
                if band <= i < band + band_width:
                    c = hsv(hue_base + i * 0.017, 0.28, random.uniform(0.35, 1.0))
                else:
                    c = hsv(random.random(), 0.9, random.choice((0.0, 0.0, 0.03, 0.12, 0.4)))
                set_pixel(strip, i, c)
            frame(strip, 0.04)
