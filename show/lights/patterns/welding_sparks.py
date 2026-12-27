"""Hot welding sparks shoot away from a bright arc and fade from white to orange."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class WeldingSparks(Pattern):
    @classmethod
    def get_id(cls):
        return 75

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        sparks = []
        for tick in range(130):
            if random.random() < 0.72:
                sparks.append([random.uniform(n * 0.35, n * 0.65), random.uniform(-2.2, 2.2), random.uniform(-1.3, 1.3), random.randint(5, 12)])
            pixels = [BLACK] * n
            for spark in sparks:
                p, vx, vy, life = spark
                idx = int(p)
                for k in range(life):
                    q = idx - int(vx * k * 0.5)
                    if 0 <= q < n:
                        pixels[q] = add(pixels[q], hsv(0.07 - k * 0.006, 0.35 + k * 0.045, max(0.0, 1 - k / life)))
                spark[0] += vx
                spark[1] += vy * 0.14
                spark[3] -= 1
            sparks = [s for s in sparks if s[3] > 0 and -10 <= s[0] <= n + 10]
            for i in range(n):
                pixels[i] = add(pixels[i], hsv(0.07, 0.9, 0.04 if random.random() > 0.05 else 0.3))
            for i, c in enumerate(pixels): set_pixel(strip, i, c)
            frame(strip, 0.025)
