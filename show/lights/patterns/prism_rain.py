"""A cascade of shifting spectral rain with bright prismatic droplets."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PrismRain(Pattern):
    @classmethod
    def get_id(cls):
        return 59

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        pixels = [BLACK] * n
        streaks = [[random.randrange(-n, 0), random.uniform(0.8, 2.2), random.random(), random.randint(3, 10)] for _ in range(max(5, n // 22))]
        for tick in range(130):
            pixels = [scale(c, 0.68) for c in pixels]
            for drop in streaks:
                pos, speed, hue, tail = drop
                for k in range(tail):
                    p = int(pos) - k
                    if 0 <= p < n:
                        pixels[p] = add(pixels[p], hsv(hue + tick * 0.001, 0.72, 1.0 - 0.72 * k / tail))
                drop[0] += speed
                if drop[0] - tail > n:
                    drop[0] = -random.randint(2, n + 2)
                    drop[1] = random.uniform(0.8, 2.2)
                    drop[2] = random.random()
                    drop[3] = random.randint(3, 10)
            for i, c in enumerate(pixels): set_pixel(strip, i, c)
            frame(strip, 0.03)
