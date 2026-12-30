"""A compact traffic-light cycle transitions through red, amber and green."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class TrafficLights(Pattern):
    @classmethod
    def get_id(cls):
        return 120

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        cycle = [((255, 0, 0), 9), ((255, 110, 0), 3), ((0, 255, 20), 8), ((255, 110, 0), 3)]
        for tick in range(100):
            t = tick % sum(x[1] for x in cycle)
            chosen = cycle[-1][0]
            for color, length in cycle:
                if t < length:
                    chosen = color
                    break
                t -= length
            for i in range(n):
                set_pixel(strip, i, scale(chosen, 0.3 + 0.7 * (0.5 + 0.5 * math.sin(i * 0.08 + tick * 0.03))))
            frame(strip, 0.06)
