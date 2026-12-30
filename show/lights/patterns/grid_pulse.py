"""A digital grid lights up in traveling rows of bright cyan intersections."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GridPulse(Pattern):
    @classmethod
    def get_id(cls):
        return 181

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                x=i/max(1,n-1)
                vertical=max(0.0,1-abs(math.sin(x*38+tick*0.025))/0.16)
                horizontal=max(0.0,1-abs(math.sin(tick*0.12+x*5))/0.18)
                node=max(vertical,horizontal*0.6)
                set_pixel(strip,i,add((0,3,12),hsv(0.52,0.82,node)))
            frame(strip,0.025)
