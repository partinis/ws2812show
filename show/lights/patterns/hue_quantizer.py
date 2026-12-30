"""A smooth rainbow is quantized into chunky color bands that step and glide."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class HueQuantizer(Pattern):
    @classmethod
    def get_id(cls):
        return 113

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            steps = 7 + (tick // 18) % 6
            for i in range(n):
                h = (i / max(1, n) + tick * 0.003) % 1.0
                h = round(h * steps) / steps
                set_pixel(strip, i, hsv(h, 0.94, 0.95))
            frame(strip, 0.03)
