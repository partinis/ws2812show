"""A luminous flower of color repeatedly blooms outward from the center of the strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CenterBloom(Pattern):
    @classmethod
    def get_id(cls):
        return 85

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        center = (n - 1) / 2
        for tick in range(140):
            radius = (tick * 1.25) % max(4, n * 0.62)
            for i in range(n):
                d = abs(i - center)
                ring = max(0.0, 1.0 - abs(d - radius) / 3.5)
                core = math.exp(-d / max(1.0, n * 0.12)) * 0.12
                set_pixel(strip, i, hsv(0.78 - d / max(1, n) * 0.25 + tick * 0.002, 0.82, min(1.0, core + ring)))
            frame(strip, 0.03)
