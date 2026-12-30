"""A circular portal powers up with a growing radiant rim and inner shimmer."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PortalOpening(Pattern):
    @classmethod
    def get_id(cls):
        return 191

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            radius=0.04+0.42*(0.5+0.5*math.sin(tick*0.045))
            for i in range(n):
                x=abs(i-(n-1)/2)/max(1,n/2)
                rim=max(0.0,1-abs(x-radius)/0.035)
                inside=1.0 if x<radius else 0.0
                swirl=max(0.0,math.sin(x*38-tick*0.15))**8*inside
                set_pixel(strip,i,add(hsv(0.77,0.88,rim),hsv(0.55,0.8,0.08+swirl*0.42)))
            frame(strip,0.025)
