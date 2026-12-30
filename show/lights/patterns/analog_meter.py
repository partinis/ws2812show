"""A luminous meter needle swings through a segmented scale like an analog instrument."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class AnalogMeter(Pattern):
    @classmethod
    def get_id(cls):
        return 124

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            needle = int((0.5 + 0.48 * math.sin(tick * 0.085)) * max(0, n - 1))
            for i in range(n):
                hue = 0.33 - 0.33 * i / max(1, n - 1)
                scalev = 0.18 if i % max(2, n // 20) == 0 else 0.035
                if abs(i - needle) <= 1:
                    color = (255, 255, 255)
                else:
                    color = hsv(hue, 0.92, scalev)
                set_pixel(strip, i, color)
            frame(strip, 0.035)
