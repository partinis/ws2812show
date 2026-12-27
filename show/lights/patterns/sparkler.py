"""A golden sparkler sprays bright sparks with fine, fading glitter."""
from .pattern import Pattern
import random
from ._helpers import BLACK, scale, set_pixel, frame, get_strip_length

class Sparkler(Pattern):
    @classmethod
    def get_id(cls):
        return 44

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        pixels = [BLACK for _ in range(n)]
        for tick in range(150):
            pixels = [scale(c, 0.73) for c in pixels]
            for _ in range(max(4, n // 7)):
                p = random.randrange(n)
                pixels[p] = (255, random.randint(110, 235), random.randint(15, 85))
                if p > 0 and random.random() < 0.55:
                    pixels[p - 1] = (120, 45, 4)
                if p + 1 < n and random.random() < 0.55:
                    pixels[p + 1] = (100, 30, 2)
            for i, c in enumerate(pixels):
                set_pixel(strip, i, c)
            frame(strip, 0.025)
