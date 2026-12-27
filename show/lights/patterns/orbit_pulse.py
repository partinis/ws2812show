"""Opposing light pulses circle the strip like synchronized orbiting satellites."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class OrbitPulse(Pattern):
    @classmethod
    def get_id(cls):
        return 66

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            for i in range(n):
                value = 0.015
                for phase, hue in ((tick * 1.0, 0.53), (-tick * 0.73, 0.88)):
                    p = (phase + n * 0.2) % n
                    d = min(abs(i - p), n - abs(i - p))
                    value += 0.95 * math.exp(-d / max(1.5, n * 0.045))
                set_pixel(strip, i, hsv(0.53 + 0.35 * math.sin(i * 0.035 + tick * 0.04), 0.82, min(1.0, value)))
            frame(strip, 0.025)
