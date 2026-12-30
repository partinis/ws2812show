"""Pearlescent lights drift slowly with soft pink, mint and moon-white iridescence."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PearlDrift(Pattern):
    @classmethod
    def get_id(cls):
        return 168

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.045
            for i in range(n):
                x=i/max(1,n-1)
                hue=0.48+0.14*math.sin(x*5+t)+0.12*math.sin(x*11-t*0.7)
                pearl=0.55+0.45*math.sin(x*8-t*0.8)**2
                glint=max(0.0,math.sin(x*31+t*1.9))**18
                set_pixel(strip,i,add(hsv(hue,0.24,0.22+0.62*pearl),(int(90*glint),int(100*glint),int(110*glint))))
            frame(strip,0.03)
