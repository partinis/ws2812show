"""A shifting mosaic of bright color tiles reshuffles in smooth, playful transitions."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ColorMosaic(Pattern):
    @classmethod
    def get_id(cls):
        return 82

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        size = max(2, n // 18)
        cols = (n + size - 1) // size
        palette = [random.random() for _ in range(cols)]
        for tick in range(125):
            if tick % 8 == 0:
                for j in range(cols):
                    if random.random() < 0.65: palette[j] = random.random()
            for i in range(n):
                j = i // size
                local = 0.72 + 0.28 * math.sin(tick * 0.09 + j * 0.8)
                set_pixel(strip, i, hsv(palette[j] + tick * 0.001, 0.82, local))
            frame(strip, 0.035)
