"""Cool arctic blues and icy-white glints ripple across a frozen-looking strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GlacierGlow(Pattern):
    @classmethod
    def get_id(cls):
        return 61

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(120):
            t = tick * 0.08
            for i in range(n):
                x = i / max(1, n - 1)
                wave = (math.sin(x * 10 - t) + math.sin(x * 22 + t * 0.7)) / 2
                base = 0.10 + 0.28 * (wave + 1) / 2
                crack = max(0.0, math.sin(x * 39 + t * 1.8)) ** 16
                color = add(hsv(0.55 + 0.04 * wave, 0.65, base), (int(115 * crack), int(170 * crack), int(220 * crack)))
                set_pixel(strip, i, color)
            frame(strip, 0.03)
