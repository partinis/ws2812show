"""A bright energy wave launches from one end and surges down the strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class WaveCannon(Pattern):
    @classmethod
    def get_id(cls):
        return 158

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            head=(tick*2.1)%(n+12)-6
            for i in range(n):
                d=head-i
                crest=max(0.0,1-abs(d)/max(3,n*0.08))
                wake=max(0.0,1-d/max(4,n*0.28)) if d>0 else 0
                set_pixel(strip,i,add(hsv(0.53,0.75,crest**1.4),hsv(0.68,0.9,wake*0.22)))
            frame(strip,0.023)
