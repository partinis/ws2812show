"""Two moving wave sources create luminous interference bands and shifting nodes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class InterferenceRings(Pattern):
    @classmethod
    def get_id(cls):
        return 67

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            a = (tick * 1.1) % n
            b = (n - 1 - tick * 0.73) % n
            for i in range(n):
                da = min(abs(i - a), n - abs(i - a))
                db = min(abs(i - b), n - abs(i - b))
                wave = (math.sin(da * 0.42 - tick * 0.08) + math.sin(db * 0.42 - tick * 0.08)) / 2
                v = (0.08 + 0.92 * max(0.0, wave)) ** 2
                set_pixel(strip, i, hsv(0.52 + 0.18 * wave + tick * 0.001, 0.8, v))
            frame(strip, 0.025)
