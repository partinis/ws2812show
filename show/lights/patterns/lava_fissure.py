"""Glowing molten fissures brighten and cool across a dark volcanic crust."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class LavaFissure(Pattern):
    @classmethod
    def get_id(cls):
        return 73

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        cracks = [random.random() for _ in range(n)]
        for tick in range(130):
            for i in range(n):
                cracks[i] = max(0.0, cracks[i] - random.uniform(0.005, 0.045))
                if random.random() < 0.055:
                    cracks[i] = random.uniform(0.45, 1.0)
                heat = cracks[i] ** 0.7
                set_pixel(strip, i, (int(255 * heat), int(130 * heat ** 2), int(16 * heat ** 5)))
            frame(strip, 0.03)
