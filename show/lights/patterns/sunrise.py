"""A slow dawn gradient rises from deep indigo into peach and warm gold."""
from .pattern import Pattern
import math
from ._helpers import hsv, blend, set_pixel, frame, get_strip_length

class Sunrise(Pattern):
    @classmethod
    def get_id(cls):
        return 47

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        night = (7, 5, 38)
        dawn = (255, 48, 28)
        gold = (255, 170, 45)
        for tick in range(120):
            progress = tick / 119
            for i in range(n):
                x = i / max(1, n - 1)
                horizon = max(0.0, min(1.0, progress * 1.45 - x * 0.5))
                c = blend(night, dawn, horizon)
                c = blend(c, gold, max(0.0, (progress - 0.55) * (1 - x) * 1.8))
                shimmer = 0.92 + 0.08 * math.sin(tick * 0.13 + i * 0.04)
                set_pixel(strip, i, tuple(int(v * shimmer) for v in c))
            frame(strip, 0.045)
