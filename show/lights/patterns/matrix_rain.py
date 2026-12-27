"""Green digital-rain streams with fading phosphor trails."""
from .pattern import Pattern
import random
from ._helpers import BLACK, rgb, scale, set_pixel, frame, get_strip_length

class MatrixRain(Pattern):
    @classmethod
    def get_id(cls):
        return 30

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        pixels = [BLACK for _ in range(n)]
        drops = [[random.randrange(n), random.choice((1, 1, 2)), random.randint(5, 15)] for _ in range(max(4, n // 35))]
        for _ in range(150):
            pixels = [scale(c, 0.72) for c in pixels]
            for drop in drops:
                pos, speed, tail = drop
                for k in range(tail):
                    p = pos - k
                    if 0 <= p < n:
                        level = 1.0 if k == 0 else max(0.08, 0.72 * (1 - k / tail))
                        pixels[p] = (0, int(255 * level), int(45 * level))
                drop[0] += speed
                if drop[0] - tail > n:
                    drop[0] = -random.randint(0, n // 3 + 1)
                    drop[1] = random.choice((1, 1, 2))
                    drop[2] = random.randint(5, 15)
            for i, c in enumerate(pixels):
                set_pixel(strip, i, c)
            frame(strip, 0.03)
