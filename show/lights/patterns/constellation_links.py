"""Glowing star points connect and disconnect into shifting constellations."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ConstellationLinks(Pattern):
    @classmethod
    def get_id(cls):
        return 146

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        stars = sorted(random.sample(range(n), min(n, max(4, n // 12))))
        for tick in range(100):
            pix = [(0, 0, 7)] * n
            for k, p in enumerate(stars):
                pix[p] = (180, 220, 255)
                if k + 1 < len(stars):
                    q = stars[k + 1]
                    span = max(1, q - p)
                    for x in range(p + 1, q):
                        shimmer = 0.15 + 0.22 * (0.5 + 0.5 * math.sin(tick * 0.13 + x * 0.4))
                        pix[x] = add(pix[x], scale((40, 100, 210), shimmer))
            for i, c in enumerate(pix): set_pixel(strip, i, c)
            if tick % 22 == 0 and n > 6:
                stars = sorted(random.sample(range(n), min(n, max(4, n // 12))))
            frame(strip, 0.04)
