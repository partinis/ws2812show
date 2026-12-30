"""Bold red, green and blue segments chase in a classic primary-color sequence."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PrimaryRGB(Pattern):
    @classmethod
    def get_id(cls):
        return 109

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        palette = ((255, 0, 0), (0, 255, 0), (0, 0, 255))
        for tick in range(110):
            size = max(2, n // 9)
            for i in range(n):
                c = palette[((i // size) - tick // 2) % 3]
                set_pixel(strip, i, c)
            frame(strip, 0.03)
