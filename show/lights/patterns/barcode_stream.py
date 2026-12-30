"""A scanning barcode of shifting narrow and wide bars glows in electric blue and white."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BarcodeStream(Pattern):
    @classmethod
    def get_id(cls):
        return 116

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        widths = [1, 2, 1, 4, 2, 1, 3, 1, 2, 5, 1, 2]
        for tick in range(100):
            for i in range(n):
                pos = (i + tick * 2) % max(1, n)
                bar = (pos // max(1, n // 24)) % len(widths)
                lit = ((pos // max(1, n // 24)) % widths[bar]) == 0
                set_pixel(strip, i, (30, 190, 255) if lit else (0, 3, 14))
            frame(strip, 0.03)
