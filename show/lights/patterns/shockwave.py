"""Concentric shock rings ripple outward from a pulsing center point."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Shockwave(Pattern):
    @classmethod
    def get_id(cls):
        return 160

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            radius=(tick*1.25)%(n*0.65+4)
            for i in range(n):
                d=abs(i-(n-1)/2)
                ring=max(0.0,1-abs(d-radius)/2.5)**2
                secondary=max(0.0,1-abs(d-radius*0.55)/1.6)**3*0.28
                set_pixel(strip,i,hsv(0.56+0.12*math.sin(tick*0.04),0.65,min(1,ring+secondary+0.015)))
            frame(strip,0.024)
