"""A swirling wormhole opens into a luminous violet-blue vortex."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Wormhole(Pattern):
    @classmethod
    def get_id(cls):
        return 189

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.08
            for i in range(n):
                x=(i/max(1,n-1)-0.5)*2
                radius=abs(x)
                swirl=math.sin(1/(radius+0.08)*1.6-t*2)
                rim=max(0.0,1-abs(radius-(0.22+0.12*math.sin(t)))/0.07)
                glow=(0.5+0.5*swirl)**5
                set_pixel(strip,i,hsv(0.72+0.16*swirl,0.86,min(1,0.05+glow*0.55+rim*0.7)))
            frame(strip,0.025)
