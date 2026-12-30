"""Soft silver-blue fog slowly rolls across a quiet midnight landscape."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class MoonlitFog(Pattern):
    @classmethod
    def get_id(cls):
        return 204

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.035
            for i in range(n):
                x=i/max(1,n-1)
                fog=(math.sin(x*4-t)+math.sin(x*9+t*0.6)+math.sin(x*17-t*0.4))/6+0.5
                moon=max(0.0,1-abs(x-0.72)*3.2)
                set_pixel(strip,i,blend((1,3,12),(90,115,160),min(1,0.15+fog*0.48+moon*0.3)))
            frame(strip,0.03)
