"""Perspective-like light bars stream toward a vanishing point in an endless corridor."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class InfiniteCorridor(Pattern):
    @classmethod
    def get_id(cls):
        return 163

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                x=(i+tick*1.4)%n/max(1,n)
                perspective=(1/(0.08+x))%1
                bars=max(0.0,math.sin(perspective*32))**10
                set_pixel(strip,i,hsv(0.55+0.22*x,0.88,0.04+0.96*bars))
            frame(strip,0.025)
