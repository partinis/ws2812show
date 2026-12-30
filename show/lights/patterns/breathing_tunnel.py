"""A luminous tunnel appears to expand and contract in a hypnotic breathing rhythm."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BreathingTunnel(Pattern):
    @classmethod
    def get_id(cls):
        return 162

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            breath=0.5+0.5*math.sin(tick*0.075)
            for i in range(n):
                x=i/max(1,n-1)-0.5
                ring=abs(x)* (0.65+0.5*breath)
                bands=max(0.0,math.sin(ring*48-tick*0.11))**8
                center=math.exp(-x*x*35)*(0.12+0.55*breath)
                set_pixel(strip,i,hsv(0.62+0.18*breath,0.82,min(1,0.06+bands*0.75+center)))
            frame(strip,0.025)
