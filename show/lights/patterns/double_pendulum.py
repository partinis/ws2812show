"""A double-pendulum-inspired chaotic trace flickers through jewel-tone light."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class DoublePendulum(Pattern):
    @classmethod
    def get_id(cls):
        return 156

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.075
            for i in range(n):
                x=i/max(1,n-1)
                a=math.sin(t+3*x+0.8*math.sin(t*0.31))
                b=math.sin(t*1.37-5*x+1.4*math.sin(t*0.23+x))
                energy=(a-b+2)/4
                glint=max(0.0,math.cos((a+b)*3+t))**12
                set_pixel(strip,i,add(hsv(0.78+0.18*energy,0.86,0.18+0.72*energy),hsv(0.12,0.2,glint)))
            frame(strip,0.025)
