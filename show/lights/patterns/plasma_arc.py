"""Electric violet and cyan plasma arcs crawl and branch along the LED strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PlasmaArc(Pattern):
    @classmethod
    def get_id(cls):
        return 63

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(125):
            t = tick * 0.13
            for i in range(n):
                x = i / max(1, n - 1)
                line = math.sin(x * 17 + t) + 0.45 * math.sin(x * 41 - t * 1.7)
                filament = max(0.0, 1.0 - abs(line) / 0.42) ** 2
                branch = max(0.0, math.sin(x * 53 + t * 2.2)) ** 12
                color = add(hsv(0.72 + 0.12 * math.sin(t + x * 8), 0.65, filament), hsv(0.51, 0.45, branch * 0.9))
                set_pixel(strip, i, color)
            frame(strip, 0.025)
