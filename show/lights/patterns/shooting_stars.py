"""Tiny shooting stars cross the night, sparkling briefly before disappearing."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ShootingStars(Pattern):
    @classmethod
    def get_id(cls):
        return 80

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        stars = []
        pixels = [BLACK] * n
        for tick in range(140):
            pixels = [scale(c, 0.76) for c in pixels]
            if random.random() < 0.18:
                stars.append([random.uniform(-5, 0), random.uniform(1.5, 3.0), random.randint(3, 7)])
            for star in stars:
                pos, speed, tail = star
                for k in range(tail):
                    p = int(pos) - k
                    if 0 <= p < n:
                        pixels[p] = add(pixels[p], (int(255 * (1 - k / tail)), int(245 * (1 - k / tail)), int(210 * (1 - k / tail))))
                star[0] += speed
            stars = [s for s in stars if s[0] < n + 6]
            for i, c in enumerate(pixels): set_pixel(strip, i, c)
            frame(strip, 0.03)
