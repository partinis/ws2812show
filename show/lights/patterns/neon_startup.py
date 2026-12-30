"""A neon tube powers on in flickery segments before settling into a brilliant glow."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class NeonStartup(Pattern):
    @classmethod
    def get_id(cls):
        return 122

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            for i in range(n):
                progress = min(1.0, tick / 55)
                lit = i < int(n * progress)
                flicker = 0.55 + 0.45 * random.random() if tick < 62 else 1.0
                color = scale(hsv(0.82, 0.82, 1.0), flicker) if lit else (0, 0, 0)
                set_pixel(strip, i, color)
            frame(strip, 0.045)
