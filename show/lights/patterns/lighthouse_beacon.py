"""A lighthouse beacon sweeps across a dark shore with a sharp white beam and fading halo."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class LighthouseBeacon(Pattern):
    @classmethod
    def get_id(cls):
        return 118

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        span = max(1, n - 1)
        for tick in range(100):
            p = tick % (span * 2)
            head = p if p <= span else 2 * span - p
            for i in range(n):
                d = abs(i - head)
                beam = max(0.0, 1 - d / max(2.0, n * 0.13)) ** 2
                set_pixel(strip, i, add((0, 0, 8), (int(255 * beam), int(235 * beam), int(185 * beam))))
            frame(strip, 0.03)
