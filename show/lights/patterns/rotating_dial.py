"""A luminous instrument dial rotates with tick marks and a bright pointer."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RotatingDial(Pattern):
    @classmethod
    def get_id(cls):
        return 182

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            pointer=(tick*1.3)%n
            for i in range(n):
                mark=1.0 if i%max(2,n//12)==0 else 0.08
                d=min(abs(i-pointer),n-abs(i-pointer))
                needle=max(0.0,1-d/2.0)
                set_pixel(strip,i,add(hsv(0.56,0.4,mark*0.35),hsv(0.1,0.8,needle)))
            frame(strip,0.025)
