"""A dreamy pastel haze flows through soft lavender, peach, mint and sky blue."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PastelDream(Pattern):
    @classmethod
    def get_id(cls):
        return 176

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.04
            for i in range(n):
                x=i/max(1,n-1)
                h=0.76+0.19*math.sin(x*4+t)+0.08*math.sin(x*9-t*0.7)
                s=0.28+0.18*(0.5+0.5*math.sin(x*6+t))
                v=0.72+0.28*(0.5+0.5*math.sin(x*5-t*0.8))
                set_pixel(strip,i,hsv(h,s,v))
            frame(strip,0.03)
