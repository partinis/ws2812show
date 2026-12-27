"""Expanding water rings travel outward from changing drop points."""
from .pattern import Pattern
import math, random
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class WaterRipple(Pattern):
    @classmethod
    def get_id(cls):
        return 43

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        center = random.randrange(n)
        age = 0
        for tick in range(150):
            if age > n * 1.25:
                center = random.randrange(n)
                age = 0
            age += 1.35
            for i in range(n):
                distance = abs(i - center)
                ring = max(0.0, 1.0 - abs(distance - age) / 3.2)
                glow = max(0.0, 1.0 - distance / (n * 0.8)) * 0.14
                c = (0, int(12 + 45 * glow + 220 * ring), int(30 + 70 * glow + 255 * ring))
                set_pixel(strip, i, c)
            frame(strip, 0.03)
