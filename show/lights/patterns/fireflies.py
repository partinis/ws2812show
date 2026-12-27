"""Warm fireflies pulse and drift gently along a dark green strip."""
from .pattern import Pattern
import math, random
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class Fireflies(Pattern):
    @classmethod
    def get_id(cls):
        return 34

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        bugs = [{'x': random.randrange(n), 'phase': random.random() * 6.28,
                 'speed': random.uniform(0.035, 0.09), 'hue': random.choice((0.12, 0.18, 0.27))}
                for _ in range(max(10, n // 18))]
        for tick in range(140):
            pixels = [scale((4, 18, 8), 1.0) for _ in range(n)]
            for bug in bugs:
                bug['phase'] += bug['speed']
                bug['x'] = (bug['x'] + 0.12 * math.sin(bug['phase'] * 0.6)) % n
                brightness = max(0.0, math.sin(bug['phase'])) ** 3
                p = int(bug['x'])
                c = hsv(bug['hue'], 0.72, brightness)
                pixels[p] = c
                for d, factor in ((1, 0.22), (-1, 0.22), (2, 0.07), (-2, 0.07)):
                    q = (p + d) % n
                    pixels[q] = tuple(min(255, pixels[q][k] + int(c[k] * factor)) for k in range(3))
            for i, c in enumerate(pixels):
                set_pixel(strip, i, c)
            frame(strip, 0.03)
