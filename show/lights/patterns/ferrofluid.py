"""Glossy magnetic spikes rise and fall across a dark metallic-looking field."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Ferrofluid(Pattern):
    @classmethod
    def get_id(cls):
        return 153

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t=tick*0.08
            for i in range(n):
                x=i/max(1,n-1)
                spikes=(abs(math.sin(x*11+t))+0.55*abs(math.sin(x*23-t*0.7)))/1.55
                ridge=max(0.0,spikes-0.42)**1.8
                sheen=max(0.0,math.sin(x*37-t*1.8))**16
                set_pixel(strip,i,add(hsv(0.58,0.45,0.08+0.22*spikes),hsv(0.53,0.16,min(1,ridge*1.7+sheen*0.8))))
            frame(strip,0.025)
