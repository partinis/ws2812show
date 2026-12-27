"""Several colored meteors glide along the strip with luminous tails."""
from .pattern import Pattern
import random
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class MeteorShower(Pattern):
    @classmethod
    def get_id(cls):
        return 45

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        meteors = [{'p': random.randint(-n, 0), 'speed': random.choice((1, 1, 2)),
                    'tail': random.randint(8, max(9, n // 8)), 'hue': random.random()}
                   for _ in range(5)]
        for tick in range(150):
            pixels = [BLACK for _ in range(n)]
            for m in meteors:
                m['p'] += m['speed']
                if m['p'] - m['tail'] > n:
                    m.update(p=random.randint(-n // 2, 0), speed=random.choice((1, 1, 2)), hue=random.random())
                for d in range(m['tail']):
                    p = m['p'] - d
                    if 0 <= p < n:
                        c = scale(hsv(m['hue'], 0.78, 1), (1 - d / m['tail']) ** 1.6)
                        old = pixels[p]
                        pixels[p] = tuple(min(255, old[k] + c[k]) for k in range(3))
            for i, c in enumerate(pixels):
                set_pixel(strip, i, c)
            frame(strip, 0.03)
