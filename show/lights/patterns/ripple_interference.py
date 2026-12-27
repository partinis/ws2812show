"""Multiple expanding ripples overlap to form a constantly changing water-light interference field."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RippleInterference(Pattern):
    @classmethod
    def get_id(cls):
        return 94

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        centers = [n * 0.2, n * 0.73, n * 0.48]
        for tick in range(140):
            if tick % 32 == 0:
                centers = [random.uniform(0, max(1, n - 1)) for _ in centers]
            for i in range(n):
                signal = 0.0
                for j, center in enumerate(centers):
                    d = abs(i - center)
                    signal += math.sin(d * (0.34 + j * 0.035) - tick * (0.11 + j * 0.018)) / (1 + d * 0.012)
                v = max(0.0, min(1.0, (signal / len(centers) + 0.25) * 1.6))
                set_pixel(strip, i, hsv(0.50 + 0.08 * signal, 0.72, v))
            frame(strip, 0.025)
