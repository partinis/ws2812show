"""Pink cherry-blossom petals drift and sparkle against a soft spring twilight."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CherryBlossom(Pattern):
    @classmethod
    def get_id(cls):
        return 130

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        petals = [[random.uniform(-5, n), random.uniform(0.15, 0.65), random.random() * 6.28] for _ in range(max(8, n // 12))]
        for tick in range(100):
            pix = [(3, 0, 7)] * n
            for petal in petals:
                petal[0] += petal[1]
                petal[2] += 0.18
                if petal[0] > n + 2: petal[0] = -random.uniform(1, n * 0.4)
                p = int(petal[0])
                if 0 <= p < n:
                    c = hsv(0.91 + 0.03 * math.sin(petal[2]), 0.38, 0.45 + 0.5 * abs(math.sin(petal[2])))
                    pix[p] = add(pix[p], c)
            for i, c in enumerate(pix): set_pixel(strip, i, c)
            frame(strip, 0.035)
