"""Sudden white-blue lightning flashes crackle across a storm-dark sky."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ThunderFlash(Pattern):
    @classmethod
    def get_id(cls):
        return 79

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        level = [0.0] * n
        for tick in range(130):
            level = [v * 0.72 for v in level]
            if random.random() < 0.22:
                start = random.randrange(n)
                span = random.randint(max(2, n // 12), max(3, n // 3))
                for k in range(span):
                    p = min(n - 1, start + k)
                    branch = 1.0 if random.random() > 0.16 else 0.25
                    level[p] = max(level[p], branch * random.uniform(0.65, 1.0))
                if random.random() < 0.4:
                    level = [max(v, 0.45) for v in level]
            for i, v in enumerate(level):
                set_pixel(strip, i, hsv(0.58, 0.28, v))
            frame(strip, 0.04)
