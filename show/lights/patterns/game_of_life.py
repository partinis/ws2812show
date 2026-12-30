"""A one-dimensional cellular-life strip grows, changes and self-organizes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GameOfLife(Pattern):
    @classmethod
    def get_id(cls):
        return 149

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        cells = [random.randint(0,1) for _ in range(n)]
        rule = random.choice((30, 45, 54, 90, 110, 150))
        for tick in range(100):
            for i, alive in enumerate(cells):
                if alive: set_pixel(strip, i, hsv(0.54 + (i/n)*0.25 + tick*0.002, 0.8, 1.0))
                else: set_pixel(strip, i, (0, 0, 3))
            frame(strip, 0.026)
            nxt = []
            for i in range(n):
                code = (cells[(i-1)%n] << 2) | (cells[i] << 1) | cells[(i+1)%n]
                nxt.append((rule >> code) & 1)
            cells = nxt
            if tick % 24 == 23: rule = random.choice((30, 45, 54, 90, 110, 150))
