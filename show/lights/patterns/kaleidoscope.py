"""Symmetric jewel-tone facets fold and unfold along the LED strip."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class Kaleidoscope(Pattern):
    @classmethod
    def get_id(cls):
        return 52

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(150):
            t = tick * 0.06
            for i in range(n):
                mirror_x = min(i, n - 1 - i) / max(1, n // 2)
                facet = abs(math.sin(mirror_x * 18 + t) * math.cos(mirror_x * 7 - t * 0.7))
                hue = (0.68 + facet * 0.28 + 0.08 * math.sin(t + mirror_x * 9)) % 1
                set_pixel(strip, i, hsv(hue, 0.92, 0.18 + facet * 0.82))
            frame(strip, 0.028)
