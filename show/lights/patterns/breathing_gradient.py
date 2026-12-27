"""The entire strip slowly inhales and exhales through a silky rainbow gradient."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BreathingGradient(Pattern):
    @classmethod
    def get_id(cls):
        return 84

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(150):
            breath = 0.12 + 0.88 * (0.5 + 0.5 * math.sin(tick * 0.065)) ** 1.7
            for i in range(n):
                set_pixel(strip, i, hsv(0.72 * i / max(1, n - 1) + tick * 0.0015, 0.86, breath))
            frame(strip, 0.03)
