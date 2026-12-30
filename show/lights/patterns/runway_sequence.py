"""Airport runway edge lights chase in crisp cool white with blue approach markers."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RunwaySequence(Pattern):
    @classmethod
    def get_id(cls):
        return 121

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            for i in range(n):
                marker = i % max(4, n // 8) == 0
                chase = (i - tick * 2) % max(5, n // 7) == 0
                if marker:
                    c = (20, 65, 255)
                elif chase:
                    c = (255, 255, 220)
                else:
                    c = (10, 12, 20)
                set_pixel(strip, i, c)
            frame(strip, 0.035)
