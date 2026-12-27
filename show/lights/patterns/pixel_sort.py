"""Bright color fragments reorder into smooth bands, then scatter into a new arrangement."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PixelSort(Pattern):
    @classmethod
    def get_id(cls):
        return 96

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        size = max(1, n // 30)
        values = [random.random() for _ in range((n + size - 1) // size)]
        for tick in range(130):
            if tick % 10 == 0:
                values.sort(reverse=(tick // 10) % 2 == 0)
                if random.random() < 0.55: random.shuffle(values)
            for i in range(n):
                j = i // size
                hue = values[j]
                v = 0.28 + 0.72 * (0.5 + 0.5 * math.sin(tick * 0.09 + j * 0.4))
                set_pixel(strip, i, hsv(hue, 0.88, v))
            frame(strip, 0.035)
