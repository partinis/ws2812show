"""A tiny ant-like state machine lays down a colorful trail of evolving digital tiles."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class LangtonsAnt(Pattern):
    @classmethod
    def get_id(cls):
        return 141

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        cells = [0] * n
        pos, direction = n // 2, 1
        for tick in range(100):
            for _ in range(4):
                cells[pos] = (cells[pos] + 1) % 4
                direction = (direction + (1 if cells[pos] in (1, 3) else -1)) % 2
                pos = (pos + (1 if direction else -1)) % n
            for i, state_value in enumerate(cells):
                set_pixel(strip, i, hsv(state_value / 4 + tick * 0.001, 0.88, 0.95 if state_value else 0.015))
            frame(strip, 0.04)
