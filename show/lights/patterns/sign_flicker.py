"""A colorful neon sign sputters, buzzes and finally glows steadily."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SignFlicker(Pattern):
    @classmethod
    def get_id(cls):
        return 123

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            whole_off = random.random() < (0.42 if tick < 22 else 0.08 if tick < 50 else 0.01)
            for i in range(n):
                segment_off = random.random() < 0.035
                hue = 0.78 + 0.1 * math.sin(i * 0.04)
                value = 0.0 if whole_off or segment_off else random.uniform(0.7, 1.0) if tick < 50 else 1.0
                set_pixel(strip, i, hsv(hue, 0.8, value))
            frame(strip, 0.04)
