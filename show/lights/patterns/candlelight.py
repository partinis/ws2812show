"""A warm candle-like glow flickers organically with amber and golden highlights."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Candlelight(Pattern):
    @classmethod
    def get_id(cls):
        return 74

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        level = 0.7
        for tick in range(130):
            level = max(0.32, min(1.0, level + random.uniform(-0.15, 0.13)))
            for i in range(n):
                x = i / max(1, n - 1)
                local = level * (0.82 + 0.18 * math.sin(tick * 0.19 + x * 4)) * random.uniform(0.86, 1.0)
                set_pixel(strip, i, hsv(0.075 + 0.035 * math.sin(tick * 0.11 + x * 3), 0.82, local))
            frame(strip, 0.04)
