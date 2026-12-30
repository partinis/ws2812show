"""A chain of rotating gear-like waves passes mechanical energy from one end to the other."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GearTrain(Pattern):
    @classmethod
    def get_id(cls):
        return 184

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                x=i/max(1,n-1)
                phase=tick*0.09-x*9
                tooth=max(0.0,math.cos(phase*5+0.45*math.sin(phase)))**10
                groove=max(0.0,math.sin(phase*2))
                set_pixel(strip,i,hsv(0.11+0.08*groove,0.85,0.08+0.78*tooth))
            frame(strip,0.025)
