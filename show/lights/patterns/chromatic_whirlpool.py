"""A vivid chromatic whirlpool spins through a spectrum of saturated liquid colors."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ChromaticWhirlpool(Pattern):
    @classmethod
    def get_id(cls):
        return 144

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.08
            for i in range(n):
                x = i / max(1, n - 1) - 0.5
                angle = math.atan2(math.sin(x * math.pi * 2), math.cos(x * math.pi * 2))
                swirl = math.sin(abs(x) * 24 - t * 1.7 + angle * 3)
                hue = (0.52 + 0.45 * math.sin(t + x * 8 + angle)) % 1.0
                set_pixel(strip, i, hsv(hue, 0.92, 0.18 + 0.82 * (0.5 + 0.5 * swirl) ** 2))
            frame(strip, 0.03)
