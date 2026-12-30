"""A retro split-flap display flips through rows of luminous changing segments."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SplitFlap(Pattern):
    @classmethod
    def get_id(cls):
        return 193

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            phase=tick//3
            for i in range(n):
                cell=i//max(1,n//10)
                flip=(phase+cell*7)%12
                edge=1.0 if flip in (0,1,6,7) else 0.18
                hue=(cell*0.1+phase*0.025)%1
                set_pixel(strip,i,hsv(hue,0.75,edge*(0.7+0.3*math.sin(tick*0.1+i))))
            frame(strip,0.03)
