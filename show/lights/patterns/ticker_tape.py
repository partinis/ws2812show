"""A scrolling stream of glowing pixel-like glyphs travels across the strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class TickerTape(Pattern):
    @classmethod
    def get_id(cls):
        return 125

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        message = '101100111010011010110010'
        for tick in range(100):
            for i in range(n):
                bit = int(message[(i + tick) % len(message)])
                v = 1.0 if bit else 0.03
                set_pixel(strip, i, hsv(0.31 + 0.04 * math.sin(i * 0.1), 0.82, v))
            frame(strip, 0.045)
