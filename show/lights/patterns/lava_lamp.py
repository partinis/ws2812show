"""Slow molten blobs drift through rich red, orange and gold."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class LavaLamp(Pattern):
    @classmethod
    def get_id(cls):
        return 37

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(130):
            t = tick * 0.045
            for i in range(n):
                x = i / max(1, n - 1)
                field = (math.sin(x * 5.2 + t) + math.sin(x * 8.7 - t * 0.8) + math.sin(x * 2.8 + t * 1.3)) / 3
                heat = max(0.0, min(1.0, 0.48 + 0.52 * field))
                hue = 0.015 + 0.09 * heat
                set_pixel(strip, i, hsv(hue, 0.98, 0.12 + 0.88 * heat))
            frame(strip, 0.035)
