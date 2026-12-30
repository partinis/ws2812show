"""A futuristic reactor core charges, pulses and releases waves of turquoise energy."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ReactorCore(Pattern):
    @classmethod
    def get_id(cls):
        return 185

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            cycle=tick%55
            charge=min(1,cycle/35)
            release=max(0.0,1-abs(cycle-43)/10)
            for i in range(n):
                x=abs(i-(n-1)/2)/max(1,n/2)
                core=(1-x)**2*charge
                rings=max(0.0,math.sin(x*35-cycle*0.22))**10*release
                set_pixel(strip,i,hsv(0.48+0.08*charge,0.86,min(1,0.04+core+0.8*rings)))
            frame(strip,0.025)
