"""Digital binary pulses propagate as bright zeros and ones through a data-stream field."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BinaryRipple(Pattern):
    @classmethod
    def get_id(cls):
        return 114

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            for i in range(n):
                bit = ((i * 17 + tick * 7) ^ (i >> 2)) & 1
                pulse = 0.18 + 0.82 * (0.5 + 0.5 * math.sin(tick * 0.12 - i * 0.09))
                set_pixel(strip, i, (0, int((25 + 230 * bit) * pulse), int((40 + 190 * (1 - bit)) * pulse)))
            frame(strip, 0.03)
