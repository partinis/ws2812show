"""A silky luminous ribbon folds and rolls through elegant champagne and jewel hues."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SatinRibbon(Pattern):
    @classmethod
    def get_id(cls):
        return 169

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.055
            for i in range(n):
                x=i/max(1,n-1)
                fold=math.sin(x*9+t+0.65*math.sin(x*3-t*0.4))
                sheen=max(0.0,math.cos(fold*3.1))**12
                value=0.25+0.48*(fold+1)/2+0.42*sheen
                set_pixel(strip,i,hsv(0.78+0.12*math.sin(x*2+t*0.2),0.62,min(1,value)))
            frame(strip,0.027)
