"""Clean evenly spaced light pulses race through the strip in programmable-looking bursts."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PulseTrain(Pattern):
    @classmethod
    def get_id(cls):
        return 105

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            for i in range(n):
                phase = (i - tick * 1.7) % max(4, n // 5)
                pulse = max(0.0, 1 - phase / max(2.0, n * 0.035))
                value = 0.025 + pulse ** 2
                set_pixel(strip, i, hsv(0.55 + 0.25 * math.sin(i * 0.035), 0.86, value))
            frame(strip, 0.025)
