"""Pulses bounce between invisible walls, leaving colorful fading echoes."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class EchoChamber(Pattern):
    @classmethod
    def get_id(cls):
        return 161

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            phase=tick%(2*max(1,n-1))
            head=phase if phase<n else 2*(n-1)-phase
            for i in range(n):
                d=abs(i-head)
                v=math.exp(-d/max(2,n*0.045))
                echoes=0.0
                for k in range(1,5): echoes+=0.18*math.exp(-abs(i-(head-k*max(2,n//7)))/max(1,n*0.025))
                set_pixel(strip,i,hsv(0.48+0.1*k if n else 0.5,0.8,min(1,v+echoes)))
            frame(strip,0.025)
