"""Faceted gemstone colors rotate through sharp emerald, ruby and sapphire glints."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GemstoneFacets(Pattern):
    @classmethod
    def get_id(cls):
        return 167

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        palette=[0.0,0.33,0.58,0.78,0.92]
        for tick in range(105):
            for i in range(n):
                facet=int((i*0.19+math.sin(i*0.11+tick*0.05)*2+tick*0.08))%len(palette)
                edge=0.55+0.45*abs(math.sin(i*0.41-tick*0.09))
                sparkle=max(0.0,math.sin(i*0.7+tick*0.23))**20
                set_pixel(strip,i,add(hsv(palette[facet],0.75,edge),(int(140*sparkle),int(160*sparkle),int(180*sparkle))))
            frame(strip,0.025)
