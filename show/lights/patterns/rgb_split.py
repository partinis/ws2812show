"""Red, green and blue channels drift apart and recombine in a chromatic-aberration effect."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RGBSplit(Pattern):
    @classmethod
    def get_id(cls):
        return 112

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            shift_r = int(3 + 3 * math.sin(tick * 0.07))
            shift_g = int(3 + 3 * math.sin(tick * 0.07 + 2.1))
            shift_b = int(3 + 3 * math.sin(tick * 0.07 + 4.2))
            for i in range(n):
                r = 255 if (i + shift_r) % max(5, n // 7) < max(1, n // 25) else 0
                g = 255 if (i + shift_g) % max(6, n // 6) < max(1, n // 24) else 0
                b = 255 if (i + shift_b) % max(7, n // 5) < max(1, n // 26) else 0
                set_pixel(strip, i, (r, g, b))
            frame(strip, 0.035)
