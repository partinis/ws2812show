"""Luxurious jewel-toned folds glide like velvet fabric catching soft stage light."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class VelvetDrape(Pattern):
    @classmethod
    def get_id(cls):
        return 147

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.045
            for i in range(n):
                x = i / max(1, n - 1)
                folds = (math.cos(x * 17 + 1.2 * math.sin(x * 4 - t) - t) + 1) / 2
                shade = 0.13 + 0.87 * folds ** 2
                hue = 0.76 + 0.12 * math.sin(x * 3 + t * 0.3)
                set_pixel(strip, i, hsv(hue, 0.83, shade))
            frame(strip, 0.04)
