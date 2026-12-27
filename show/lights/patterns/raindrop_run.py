"""Individual rain drops race along a dark strip, each with a soft blue trail."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RaindropRun(Pattern):
    @classmethod
    def get_id(cls):
        return 78

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        drops = []
        for tick in range(130):
            if random.random() < 0.45:
                drops.append([random.uniform(-5, 0), random.uniform(1.1, 2.4), random.uniform(0.65, 1.0)])
            pixels = [BLACK] * n
            for drop in drops:
                pos, speed, power = drop
                for k in range(5):
                    p = int(pos) - k
                    if 0 <= p < n:
                        pixels[p] = add(pixels[p], hsv(0.55, 0.75, power * (1 - k / 5) ** 2))
                drop[0] += speed
            drops = [d for d in drops if d[0] < n + 5]
            for i, c in enumerate(pixels): set_pixel(strip, i, c)
            frame(strip, 0.025)
