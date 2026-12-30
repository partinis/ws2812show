"""Soft resonant chime waves ring out in overlapping musical harmonics."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class HarmonicChimes(Pattern):
    @classmethod
    def get_id(cls):
        return 157

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        notes=[0,4,7,11,14,19]
        for tick in range(105):
            t=tick*0.04
            for i in range(n):
                x=i/max(1,n-1)
                sound=0
                for j,note in enumerate(notes):
                    env=max(0.0,math.sin(t*0.23-j*0.82))**2
                    sound+=env*max(0.0,math.sin(x*(note+5)*math.pi+t*(1+j*0.08)))**6
                v=min(1.0,0.03+sound/2.5)
                set_pixel(strip,i,hsv(0.54+0.09*math.sin(x*5+t),0.62,v))
            frame(strip,0.03)
