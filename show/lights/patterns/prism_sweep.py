"""A broad spectral prism sweeps across the strip with bright glassy highlights."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class PrismSweep(Pattern):
    @classmethod
    def get_id(cls):
        return 56

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        width = max(12.0, n / 3.0)
        for tick in range(150):
            center = (tick * 2.2) % (n + width * 2) - width
            for i in range(n):
                d = abs(i - center)
                strength = max(0.0, 1 - d / width)
                hue = (i / max(1, n) + tick * 0.006) % 1
                value = 0.025 + 0.975 * strength ** 0.55
                sat = 0.95 - 0.35 * max(0.0, math.sin((i + tick * 3) * 0.12))
                set_pixel(strip, i, hsv(hue, sat, value))
            frame(strip, 0.025)
