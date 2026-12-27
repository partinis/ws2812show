"""A handful of colorful balls bounce with simple gravity and elastic rebounds."""
from .pattern import Pattern
import random
from ._helpers import BLACK, hsv, add, scale, set_pixel, frame, get_strip_length

class BouncingBalls(Pattern):
    @classmethod
    def get_id(cls):
        return 33

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        count = 6
        balls = []
        for j in range(count):
            balls.append({'x': random.random() * max(1, n - 1), 'v': random.uniform(-1.5, 1.5),
                          'h': j / count, 'phase': random.random() * 2.0})
        for tick in range(140):
            pixels = [BLACK for _ in range(n)]
            for ball in balls:
                ball['phase'] += 0.11
                ball['v'] += 0.17
                ball['x'] += ball['v']
                if ball['x'] >= n - 1:
                    ball['x'] = n - 1
                    ball['v'] *= -0.91
                elif ball['x'] <= 0:
                    ball['x'] = 0
                    ball['v'] = abs(ball['v']) * 0.91
                p = int(round(ball['x']))
                color = hsv(ball['h'], 0.9, 0.55 + 0.45 * abs(__import__('math').sin(ball['phase'])))
                pixels[p] = add(pixels[p], color)
                if p > 0:
                    pixels[p - 1] = add(pixels[p - 1], scale(color, 0.18))
                if p + 1 < n:
                    pixels[p + 1] = add(pixels[p + 1], scale(color, 0.18))
            for i, c in enumerate(pixels):
                set_pixel(strip, i, c)
            frame(strip, 0.025)
