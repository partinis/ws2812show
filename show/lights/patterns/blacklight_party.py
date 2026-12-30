"""A UV-inspired party glow makes neon pigments pulse under a midnight-purple wash."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BlacklightParty(Pattern):
    @classmethod
    def get_id(cls):
        return 177

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                band=int((i//max(1,n//8))+tick//5)%6
                pulse=0.55+0.45*math.sin(tick*0.11+i*0.04)**2
                hues=[0.82,0.54,0.92,0.28,0.72,0.46]
                set_pixel(strip,i,hsv(hues[band],1.0,pulse))
            frame(strip,0.025)
