"""Fine silky ripples glide through a soft, luxurious gradient of color."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SilkRipple(Pattern):
    @classmethod
    def get_id(cls):
        return 170

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.07
            for i in range(n):
                x=i/max(1,n-1)
                wave=math.sin(x*14-t+math.sin(x*5+t*0.4)*2)
                fine=math.sin(x*42-t*1.3)
                v=0.2+0.52*(wave+1)/2+0.28*max(0.0,fine)**10
                set_pixel(strip,i,hsv(0.82+0.1*wave,0.52,min(1,v)))
            frame(strip,0.028)
