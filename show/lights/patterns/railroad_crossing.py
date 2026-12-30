"""Alternating red crossing lamps flash with a brief warning pause between cycles."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RailroadCrossing(Pattern):
    @classmethod
    def get_id(cls):
        return 119

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            phase = tick % 12
            left = phase in (0, 1, 4, 5)
            right = phase in (2, 3, 6, 7)
            for i in range(n):
                is_left = i < n // 2
                on = left if is_left else right
                set_pixel(strip, i, (255, 0, 0) if on else (4, 0, 0))
            frame(strip, 0.07)
