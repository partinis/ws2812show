"""A shimmering mirage bends hot amber and pale-blue light over the horizon."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class DesertHeatwave(Pattern):
    @classmethod
    def get_id(cls):
        return 205

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.08
            for i in range(n):
                x=i/max(1,n-1)
                shimmer=math.sin(x*25+t+2*math.sin(x*5-t*0.4))
                heat=0.5+0.5*shimmer
                sky=max(0.0,1-x)
                hue=0.08+0.48*max(0,1-x*1.55)
                set_pixel(strip,i,hsv(hue,0.72,0.28+0.72*heat*(0.65+0.35*sky)))
            frame(strip,0.025)
