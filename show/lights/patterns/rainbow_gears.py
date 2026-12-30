"""Interlocking spectral gear waves rotate at different speeds and directions."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RainbowGears(Pattern):
    @classmethod
    def get_id(cls):
        return 199

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                x=i/max(1,n-1)
                g1=math.sin(x*16+tick*0.1)
                g2=math.sin(x*27-tick*0.065+2)
                tooth=max(0.0,math.cos(g1*3+g2*2))**7
                set_pixel(strip,i,hsv((x*0.8+tick*0.002+0.15*g2)%1,0.9,0.1+0.9*tooth))
            frame(strip,0.025)
