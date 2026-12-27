"""A smooth pendulum-shaped pool of light swings across a full-spectrum gradient."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SpectralPendulum(Pattern):
    @classmethod
    def get_id(cls):
        return 65

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(140):
            center = (0.5 + 0.43 * math.sin(tick * 0.075)) * max(0, n - 1)
            for i in range(n):
                d = abs(i - center) / max(1, n * 0.22)
                brightness = 0.025 + 0.975 * math.exp(-d * d * 2.2)
                set_pixel(strip, i, hsv(i / max(1, n) + tick * 0.002, 0.88, brightness))
            frame(strip, 0.025)
