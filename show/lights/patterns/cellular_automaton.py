"""A colorful one-dimensional cellular automaton evolves into intricate living patterns."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CellularAutomaton(Pattern):
    @classmethod
    def get_id(cls):
        return 140

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        row = [random.randint(0, 1) for _ in range(n)]
        for tick in range(100):
            next_row = [0] * n
            for i in range(n):
                left, mid, right = row[(i - 1) % n], row[i], row[(i + 1) % n]
                code = (left << 2) | (mid << 1) | right
                next_row[i] = (code in (1, 2, 4, 7)) if tick % 2 == 0 else (code in (0, 1, 2, 5))
            row = [int(x) for x in next_row]
            for i, bit in enumerate(row):
                set_pixel(strip, i, hsv(0.48 + (i / max(1, n)) * 0.35, 0.82, 1.0 if bit else 0.015))
            frame(strip, 0.04)
