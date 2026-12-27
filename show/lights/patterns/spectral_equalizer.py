"""Colorful frequency bands rise and fall like a graphic equalizer made of light."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SpectralEqualizer(Pattern):
    @classmethod
    def get_id(cls):
        return 89

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        bands = max(4, min(16, n // 8))
        for tick in range(135):
            heights = [0.15 + 0.85 * (0.5 + 0.5 * math.sin(tick * (0.045 + j * 0.003) + j * 1.7)) for j in range(bands)]
            for i in range(n):
                band = min(bands - 1, i * bands // n)
                within = (i * bands / n) % 1.0
                led_level = 1.0 if within < heights[band] else 0.025
                set_pixel(strip, i, hsv(band / bands + tick * 0.001, 0.9, led_level))
            frame(strip, 0.03)
