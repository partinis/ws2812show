"""A brilliant solar flare erupts with hot white cores and streaming orange plasma."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SolarFlare(Pattern):
    @classmethod
    def get_id(cls):
        return 203

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            flare=max(0.0,math.sin(tick*0.045))**5
            for i in range(n):
                x=i/max(1,n-1)
                turbulence=0.5+0.5*math.sin(x*19+tick*0.16)*math.sin(x*7-tick*0.08)
                v=0.08+0.65*turbulence+0.45*flare*math.exp(-((x-0.5)**2)*20)
                set_pixel(strip,i,hsv(0.02+0.09*turbulence,0.98,min(1,v)))
            frame(strip,0.024)
