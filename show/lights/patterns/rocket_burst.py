"""A glowing rocket rises, then blossoms into an expanding two-sided burst."""
from .pattern import Pattern
import random, math
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class RocketBurst(Pattern):
    @classmethod
    def get_id(cls):
        return 46

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for cycle in range(3):
            origin = random.randint(n // 4, max(n // 4, 3 * n // 4))
            hue = random.random()
            launch = max(8, n // 5)
            for step in range(launch):
                p = int((step / max(1, launch - 1)) * (n - 1))
                for i in range(n):
                    set_pixel(strip, i, BLACK)
                set_pixel(strip, p, (255, 180, 65))
                if p > 0:
                    set_pixel(strip, p - 1, (100, 35, 5))
                frame(strip, 0.025)
            for radius in range(1, max(8, n // 6)):
                for i in range(n):
                    d = abs(i - origin)
                    if abs(d - radius) <= 1:
                        set_pixel(strip, i, scale(hsv(hue + d * 0.006), max(0.12, 1 - radius / (n / 6))))
                    else:
                        set_pixel(strip, i, BLACK)
                frame(strip, 0.035)
