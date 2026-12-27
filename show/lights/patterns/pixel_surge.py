"""Quantized blocks of electric color surge in stepped waves down the strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PixelSurge(Pattern):
    @classmethod
    def get_id(cls):
        return 69

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        block = max(2, n // 24)
        for tick in range(120):
            for i in range(n):
                cell = i // block
                wave = (math.sin(cell * 0.68 - tick * 0.13) + 1) / 2
                stepped = int(wave * 5) / 5
                set_pixel(strip, i, hsv(0.48 + cell * 0.035 + tick * 0.002, 0.9, 0.035 + stepped * 0.965))
            frame(strip, 0.03)
