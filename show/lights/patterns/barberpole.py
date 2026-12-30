"""Classic barber-pole bands roll along the strip with glossy moving highlights."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Barberpole(Pattern):
    @classmethod
    def get_id(cls):
        return 99

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(90):
            for i in range(n):
                phase = (i * 0.21 + tick * 0.16) % 1.0
                band = int(phase * 3)
                colors = ((245, 20, 38), (245, 245, 245), (20, 85, 220))
                shine = 0.72 + 0.28 * (0.5 + 0.5 * math.sin(i * 0.16 - tick * 0.12))
                set_pixel(strip, i, scale(colors[band], shine))
            frame(strip, 0.03)
