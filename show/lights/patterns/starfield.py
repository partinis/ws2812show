"""A deep-space starfield with individually twinkling stars."""
from .pattern import Pattern
import math, random
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class Starfield(Pattern):
    @classmethod
    def get_id(cls):
        return 35

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        stars = [{'p': random.randrange(n), 'phase': random.random() * 6.28,
                  'rate': random.uniform(0.04, 0.13), 'warm': random.random() < 0.25}
                 for _ in range(max(18, n // 7))]
        for _ in range(140):
            pixels = [rgb for rgb in [(0, 0, 9)] * n]
            for star in stars:
                star['phase'] += star['rate']
                value = 0.08 + 0.92 * (0.5 + 0.5 * math.sin(star['phase'])) ** 5
                c = hsv(0.12 if star['warm'] else 0.58, 0.22 if star['warm'] else 0.12, value)
                pixels[star['p']] = c
            for i, c in enumerate(pixels):
                set_pixel(strip, i, c)
            frame(strip, 0.035)
