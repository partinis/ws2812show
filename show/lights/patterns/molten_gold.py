"""Liquid gold flows in rich amber waves with bright metallic highlights."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class MoltenGold(Pattern):
    @classmethod
    def get_id(cls):
        return 137

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.07
            for i in range(n):
                x = i / max(1, n - 1)
                flow = 0.5 + 0.5 * math.sin(x * 8 - t + math.sin(x * 17 + t * 0.6))
                highlight = max(0.0, math.sin(x * 23 - t * 1.8)) ** 12
                c = hsv(0.095 - 0.045 * flow, 0.88, 0.12 + 0.78 * flow)
                set_pixel(strip, i, add(c, (int(110 * highlight), int(85 * highlight), int(20 * highlight))))
            frame(strip, 0.035)
