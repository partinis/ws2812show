"""A crisp icy burst expands from the middle into six-point-inspired sparkling rays."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SnowflakeBurst(Pattern):
    @classmethod
    def get_id(cls):
        return 133

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        center = (n - 1) / 2
        for tick in range(100):
            radius = (tick * 1.35) % max(4, n * 0.65)
            for i in range(n):
                d = abs(i - center)
                ray = max(0.0, 1 - abs(d - radius) / 2.0)
                sparkle = max(0.0, math.sin(i * 0.72 + tick * 0.19)) ** 14
                set_pixel(strip, i, add(hsv(0.55, 0.3, ray), (int(70 * sparkle), int(125 * sparkle), int(190 * sparkle))))
            frame(strip, 0.035)
