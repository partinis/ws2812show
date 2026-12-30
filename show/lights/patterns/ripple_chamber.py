"""Several soft concentric echoes pulse inside a glowing chamber of colored light."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RippleChamber(Pattern):
    @classmethod
    def get_id(cls):
        return 143

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.065
            for i in range(n):
                x = i / max(1, n - 1)
                wave = 0.5 + 0.5 * math.sin(x * 26 - t * 1.3 + 2 * math.sin(x * 5 + t * 0.4))
                envelope = 0.28 + 0.72 * math.sin(math.pi * x) ** 0.5
                set_pixel(strip, i, hsv(0.62 + 0.2 * wave, 0.8, 0.07 + 0.93 * wave ** 3 * envelope))
            frame(strip, 0.03)
