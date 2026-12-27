"""A bed of glowing embers breathes with occasional sparks and bright cinders."""
from .pattern import Pattern
import random
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class EmberGlow(Pattern):
    @classmethod
    def get_id(cls):
        return 55

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        heat = [random.random() * 0.22 for _ in range(n)]
        for tick in range(150):
            for i in range(n):
                heat[i] = max(0.0, heat[i] * random.uniform(0.84, 0.98) + random.uniform(-0.035, 0.025))
            for _ in range(max(2, n // 24)):
                p = random.randrange(n)
                heat[p] = min(1.0, heat[p] + random.uniform(0.35, 0.95))
            for i, v in enumerate(heat):
                hue = 0.015 + 0.075 * min(1.0, v * 1.4)
                set_pixel(strip, i, hsv(hue, 1.0, min(1.0, v * 1.65)))
            frame(strip, 0.035)
