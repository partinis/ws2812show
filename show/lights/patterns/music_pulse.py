"""Bass-like beats create colorful rhythmic waves that throb along the strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class MusicPulse(Pattern):
    @classmethod
    def get_id(cls):
        return 194

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            beat=max(0.0,math.sin(tick*0.21))**3
            sub=max(0.0,math.sin(tick*0.105+1))**5
            for i in range(n):
                x=i/max(1,n-1)
                spatial=0.55+0.45*math.sin(x*18-tick*0.12)
                v=0.04+0.84*beat*spatial+0.42*sub*math.exp(-((x-0.5)**2)*14)
                set_pixel(strip,i,hsv(0.88-0.38*x,0.92,min(1,v)))
            frame(strip,0.022)
