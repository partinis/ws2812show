"""Rolling ocean swells with luminous turquoise wave crests."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class OceanTide(Pattern):
    @classmethod
    def get_id(cls):
        return 36

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(130):
            t = tick * 0.07
            for i in range(n):
                x = i / max(1, n - 1)
                wave = (math.sin(x * 9.0 - t) + 0.55 * math.sin(x * 17.0 - t * 1.45 + 1.2)) / 1.55
                crest = max(0.0, wave - 0.38)
                hue = 0.56 - 0.08 * max(0.0, wave)
                value = 0.10 + 0.48 * (wave + 1) / 2 + 0.55 * crest
                set_pixel(strip, i, hsv(hue, 0.9 - 0.35 * crest, min(1.0, value)))
            frame(strip, 0.03)
