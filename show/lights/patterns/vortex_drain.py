"""A spiraling drain pulls colorful light inward toward a dark center."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class VortexDrain(Pattern):
    @classmethod
    def get_id(cls):
        return 192

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                x=abs(i-(n-1)/2)/max(1,n/2)
                phase=(1/(x+0.08))*0.85-tick*0.14
                spiral=(math.sin(phase)+1)/2
                center=max(0.0,min(1.0,x*2.4))
                set_pixel(strip,i,hsv(0.52+0.4*spiral,0.9,0.04+0.9*spiral*center))
            frame(strip,0.025)
