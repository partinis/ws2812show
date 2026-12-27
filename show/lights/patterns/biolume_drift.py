"""Deep-ocean bioluminescent organisms pulse softly and drift through midnight blue."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BiolumeDrift(Pattern):
    @classmethod
    def get_id(cls):
        return 62

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        plankton = [[random.randrange(n), random.uniform(0.018, 0.06), random.random() * 6.28, random.uniform(0.5, 1.0)] for _ in range(max(8, n // 10))]
        for tick in range(130):
            for i in range(n): set_pixel(strip, i, (0, 0, 5))
            for dot in plankton:
                pos, drift, phase, strength = dot
                dot[0] = (pos + drift) % n
                dot[2] += 0.12
                p = int(dot[0])
                glow = (0.25 + 0.75 * (0.5 + 0.5 * math.sin(dot[2]))) * strength
                for off, amount in ((0, 1), (-1, 0.25), (1, 0.25)):
                    q = (p + off) % n
                    set_pixel(strip, q, add((0, 0, 5), hsv(0.46 + 0.08 * math.sin(dot[2] * 0.4), 0.78, glow * amount)))
            frame(strip, 0.035)
