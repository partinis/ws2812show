"""Two glowing DNA strands weave past one another with bright connecting rungs."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class DoubleHelix(Pattern):
    @classmethod
    def get_id(cls):
        return 92

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(140):
            t = tick * 0.09
            for i in range(n):
                x = i / max(1, n - 1)
                a = (math.sin(x * 18 + t) + 1) / 2
                b = (math.sin(x * 18 + t + math.pi) + 1) / 2
                rung = max(0.0, 1.0 - abs(math.sin(x * 18 + t))) ** 9
                color = add(hsv(0.52, 0.9, a ** 5), hsv(0.88, 0.9, b ** 5))
                color = add(color, hsv(0.14, 0.25, rung * 0.72))
                set_pixel(strip, i, color)
            frame(strip, 0.025)
