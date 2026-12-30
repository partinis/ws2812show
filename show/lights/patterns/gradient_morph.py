"""A smooth multi-stop gradient morphs continuously through a polished color spectrum."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GradientMorph(Pattern):
    @classmethod
    def get_id(cls):
        return 175

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        stops=[0.98,0.08,0.14,0.48,0.56,0.68,0.82]
        for tick in range(110):
            shift=tick*0.007
            for i in range(n):
                x=(i/max(1,n-1)*len(stops)+shift)%len(stops)
                j=int(x); f=x-j
                h=stops[j]*(1-f)+stops[(j+1)%len(stops)]*f
                v=0.78+0.22*math.sin(i*0.07+tick*0.04)**2
                set_pixel(strip,i,hsv(h,0.82,v))
            frame(strip,0.028)
