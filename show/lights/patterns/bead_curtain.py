"""A curtain of glowing colored beads sways gently in a rhythmic breeze."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BeadCurtain(Pattern):
    @classmethod
    def get_id(cls):
        return 198

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                strand=i//max(1,n//12)
                sway=math.sin(tick*0.07+strand*0.7+i*0.035)
                bead=max(0.0,math.cos(i*0.23+tick*0.09+strand))**10
                set_pixel(strip,i,hsv(0.78+0.2*sway,0.7,0.16+0.5*(sway+1)/2+0.35*bead))
            frame(strip,0.03)
