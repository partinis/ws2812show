"""A moving heat signature shifts from deep blue through red to blazing yellow."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ThermalVision(Pattern):
    @classmethod
    def get_id(cls):
        return 179

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.055
            for i in range(n):
                x=i/max(1,n-1)
                temp=0.5+0.5*math.sin(x*8-t+1.2*math.sin(x*3+t*0.4))
                temp=max(0,min(1,temp+0.12*math.sin(x*23+t*1.4)))
                hue=0.68*(1-temp)
                set_pixel(strip,i,hsv(hue,1.0,0.18+0.82*temp))
            frame(strip,0.028)
