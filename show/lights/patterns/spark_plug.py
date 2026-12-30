"""A tiny ignition spark repeatedly charges and jumps in electric white-blue flashes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SparkPlug(Pattern):
    @classmethod
    def get_id(cls):
        return 197

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            phase=tick%24
            flash=1.0 if phase in (0,1,3) else (0.45 if phase==2 else 0.04)
            for i in range(n):
                d=abs(i-(n-1)/2)
                halo=max(0.0,1-d/max(1,n*0.42))
                crackle=random.uniform(0.72,1.0) if flash>0.5 else 1
                set_pixel(strip,i,hsv(0.55,0.28,flash*halo*crackle))
            frame(strip,0.03)
