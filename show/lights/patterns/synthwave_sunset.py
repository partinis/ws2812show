"""A retro neon sunset with glowing horizon bands and a pulsing magenta sun."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SynthwaveSunset(Pattern):
    @classmethod
    def get_id(cls):
        return 72

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            pulse = 0.85 + 0.15 * math.sin(tick * 0.08)
            for i in range(n):
                x = i / max(1, n - 1)
                horizon = max(0.0, math.sin(x * math.pi))
                bars = 0.58 if int((x * 18 + tick * 0.025) * 5) % 5 == 0 else 1.0
                hue = 0.82 - 0.15 * x + 0.02 * math.sin(tick * 0.03)
                v = (0.08 + 0.9 * horizon ** 0.7) * pulse * bars
                set_pixel(strip, i, hsv(hue, 0.88, v))
            frame(strip, 0.03)
