"""A colorful coral reef glows with warm polyps and cool drifting underwater highlights."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CoralReef(Pattern):
    @classmethod
    def get_id(cls):
        return 127

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.07
            for i in range(n):
                x = i / max(1, n - 1)
                coral = max(0.0, math.sin(x * 16 + math.sin(x * 7 + t) * 2)) ** 3
                shimmer = max(0.0, math.sin(x * 31 - t * 1.4)) ** 8
                color = add(hsv(0.91 + 0.08 * math.sin(x * 4), 0.84, coral * 0.78), hsv(0.49, 0.7, shimmer * 0.45))
                set_pixel(strip, i, color)
            frame(strip, 0.035)
