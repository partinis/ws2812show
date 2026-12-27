"""Glitchy RGB data fragments snap, skip and cascade through digital darkness."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GlitchCascade(Pattern):
    @classmethod
    def get_id(cls):
        return 70

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(125):
            pixels = [scale(hsv(0.55, 0.9, 0.10), random.uniform(0.0, 0.25)) for _ in range(n)]
            for _ in range(random.randint(3, 10)):
                start = random.randrange(n)
                width = random.randint(1, max(2, n // 12))
                hue = random.choice((0.48, 0.82, 0.96, 0.14))
                for k in range(width):
                    p = (start + k) % n
                    pixels[p] = hsv(hue, random.uniform(0.35, 1.0), random.choice((0.35, 0.7, 1.0)))
            if random.random() < 0.28:
                shift = random.randint(-3, 3)
                pixels = pixels[-shift:] + pixels[:-shift] if shift else pixels
            for i, c in enumerate(pixels): set_pixel(strip, i, c)
            frame(strip, 0.035)
