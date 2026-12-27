"""Pulsing magnetic field lines flow symmetrically between two glowing poles."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class MagneticField(Pattern):
    @classmethod
    def get_id(cls):
        return 93

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            t = tick * 0.08
            for i in range(n):
                x = (i / max(1, n - 1)) * 2 - 1
                pole = math.exp(-((x - 0.72) ** 2) / 0.018) + math.exp(-((x + 0.72) ** 2) / 0.018)
                field = (0.5 + 0.5 * math.sin(abs(x) * 22 - t * 1.4 + math.sin(t + x * 4))) ** 5
                value = min(1.0, pole * 0.75 + field * (0.12 + 0.32 * (1 - abs(x))))
                set_pixel(strip, i, hsv(0.56 + 0.2 * (1 - abs(x)), 0.8, value))
            frame(strip, 0.03)
