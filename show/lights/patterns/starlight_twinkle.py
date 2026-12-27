"""A calm night sky of fixed stars gently twinkles in icy whites and soft colors."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class StarlightTwinkle(Pattern):
    @classmethod
    def get_id(cls):
        return 88

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        stars = [[random.randrange(n), random.uniform(0.025, 0.12), random.random() * 6.28, random.choice((0.54, 0.62, 0.78))] for _ in range(max(8, n // 5))]
        for tick in range(140):
            for i in range(n): set_pixel(strip, i, (0, 0, 5))
            for pos, speed, phase, hue in stars:
                brightness = (0.10 + 0.90 * (0.5 + 0.5 * math.sin(phase + tick * speed))) ** 3
                p = int(pos)
                set_pixel(strip, p, add((0, 0, 5), hsv(hue, 0.35, brightness)))
            frame(strip, 0.035)
