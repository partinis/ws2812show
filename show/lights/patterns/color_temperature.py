"""A full-strip color-temperature sweep moves from candle warmth to icy daylight."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ColorTemperature(Pattern):
    @classmethod
    def get_id(cls):
        return 107

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        warm, neutral, cool = (255, 88, 18), (255, 235, 190), (80, 155, 255)
        for tick in range(100):
            p = 0.5 + 0.5 * math.sin(tick * 0.065)
            c = blend(warm, neutral, p) if p < 0.5 else blend(neutral, cool, (p - 0.5) * 2)
            for i in range(n):
                local = 0.85 + 0.15 * math.sin(i * 0.045 + tick * 0.03)
                set_pixel(strip, i, scale(c, local))
            frame(strip, 0.04)
