"""Charged particles accelerate between magnetic poles, leaving electric-blue sparks."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class MagneticSparks(Pattern):
    @classmethod
    def get_id(cls):
        return 138

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        particles = [[random.randrange(n), random.uniform(-1.5, 1.5), random.randint(3, 8)] for _ in range(max(6, n // 16))]
        for tick in range(100):
            pix = [(0, 0, 8)] * n
            for part in particles:
                p, v, life = part
                p += v + 0.12 * math.sin(tick * 0.13 + p * 0.03)
                if p < 0 or p >= n:
                    p = random.randrange(n)
                    v = random.uniform(-1.8, 1.8)
                part[0] = p
                part[1] = v
                part[2] -= 1
                if part[2] <= 0:
                    part[2] = random.randint(3, 8)
                    part[1] = random.uniform(-1.8, 1.8)
                q = int(p)
                pix[q] = add(pix[q], hsv(0.53 + 0.08 * math.sin(tick * 0.08), 0.55, 1.0))
            for i, c in enumerate(pix): set_pixel(strip, i, c)
            frame(strip, 0.03)
