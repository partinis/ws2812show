"""Large color fields drift gently past each other like slow-moving clouds."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ColorDrift(Pattern):
    @classmethod
    def get_id(cls):
        return 174

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.035
            for i in range(n):
                x=i/max(1,n-1)
                a=0.5+0.5*math.sin(x*4.5-t)
                b=0.5+0.5*math.sin(x*7.2+t*0.72+2)
                hue=(0.92*a+0.52*b+0.18*math.sin(t+x*2))%1
                set_pixel(strip,i,hsv(hue,0.66,0.26+0.74*max(a,b)))
            frame(strip,0.03)
