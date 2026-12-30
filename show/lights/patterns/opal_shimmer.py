"""Pastel opal colors softly refract with pearl-like moving flashes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class OpalShimmer(Pattern):
    @classmethod
    def get_id(cls):
        return 136

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.06
            for i in range(n):
                x = i / max(1, n - 1)
                wave = (math.sin(x * 12 + t) + math.sin(x * 19 - t * 0.8 + 1.8)) / 2
                glint = max(0.0, math.sin(x * 31 + t * 1.4)) ** 12
                hue = 0.52 + 0.36 * (0.5 + 0.5 * wave)
                set_pixel(strip, i, add(hsv(hue, 0.34, 0.24 + 0.52 * (wave + 1) / 2), (int(glint * 85), int(glint * 90), int(glint * 100))))
            frame(strip, 0.035)
