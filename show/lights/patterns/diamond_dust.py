"""Cool white and icy-blue diamond glints twinkle across a midnight backdrop."""
from .pattern import Pattern
import random, math
from ._helpers import BLACK, hsv, set_pixel, frame, get_strip_length

class DiamondDust(Pattern):
    @classmethod
    def get_id(cls):
        return 57

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        stars = [{'p': random.randrange(n), 'phase': random.random() * 6.28,
                  'rate': random.uniform(0.06, 0.18), 'size': random.choice((0, 1, 1, 2))}
                 for _ in range(max(22, n // 6))]
        for tick in range(150):
            pixels = [(0, 0, 8) for _ in range(n)]
            for star in stars:
                star['phase'] += star['rate']
                v = max(0.0, math.sin(star['phase'])) ** 8
                c = hsv(0.53 + 0.05 * math.sin(star['phase'] * 0.3), 0.12, v)
                p = star['p']
                pixels[p] = tuple(min(255, pixels[p][k] + c[k]) for k in range(3))
                if star['size'] and p > 0:
                    pixels[p - 1] = tuple(min(255, pixels[p - 1][k] + int(c[k] * 0.22)) for k in range(3))
                if star['size'] > 1 and p + 1 < n:
                    pixels[p + 1] = tuple(min(255, pixels[p + 1][k] + int(c[k] * 0.22)) for k in range(3))
            for i, c in enumerate(pixels):
                set_pixel(strip, i, c)
            frame(strip, 0.03)
