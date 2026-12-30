"""Two differently colored signal traces cross and drift like a dual-channel test instrument."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class DualOscilloscope(Pattern):
    @classmethod
    def get_id(cls):
        return 104

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.095
            for i in range(n):
                x = i / max(1, n - 1)
                y1 = 0.5 + 0.38 * math.sin(x * 10 - t)
                y2 = 0.5 + 0.3 * math.sin(x * 17 + t * 0.73 + 1.7)
                d1, d2 = abs(y1 - 0.5), abs(y2 - 0.5)
                v1 = max(0.0, 1 - d1 / 0.045)
                v2 = max(0.0, 1 - d2 / 0.045)
                set_pixel(strip, i, add(hsv(0.52, 0.7, v1), hsv(0.88, 0.7, v2)))
            frame(strip, 0.025)
