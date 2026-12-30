"""A row of pendulums swings in phase-shifted patterns to create elegant motion."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PendulumArray(Pattern):
    @classmethod
    def get_id(cls):
        return 154

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                x=i/max(1,n-1)
                phase=tick*0.055 + x*math.pi*5
                swing=0.5+0.5*math.sin(phase + 0.7*math.sin(tick*0.012))
                pulse=max(0.0,1-abs(swing-0.5)*2)
                set_pixel(strip,i,hsv(0.56+0.32*x,0.85,0.08+0.92*pulse**3))
            frame(strip,0.025)
