"""A sharp sonic shock front expands with a brilliant edge and vibrating wake."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SonicBoom(Pattern):
    @classmethod
    def get_id(cls):
        return 159

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            radius=(tick*1.6)%(n*0.72+5)
            for i in range(n):
                d=abs(i-(n-1)/2)
                edge=max(0.0,1-abs(d-radius)/1.8)
                wake=max(0.0,1-abs(d-radius+4)/6)*0.32
                set_pixel(strip,i,add((0,3,14),hsv(0.53,0.22,min(1,edge+wake))))
            frame(strip,0.025)
