"""Two mirrored VU-meter fields bounce to an imagined stereo audio signal."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class StereoVU(Pattern):
    @classmethod
    def get_id(cls):
        return 195

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            left=int((0.2+0.8*(0.5+0.5*math.sin(tick*0.17)))*n/2)
            right=int((0.2+0.8*(0.5+0.5*math.sin(tick*0.13+1.5)))*n/2)
            for i in range(n):
                half=i<n//2
                level=left if half else right
                pos=i if half else n-1-i
                if pos<level:
                    hue=0.32-0.32*(pos/max(1,n/2))
                    c=hsv(hue,0.95,0.95)
                else: c=(0,2,4)
                set_pixel(strip,i,c)
            frame(strip,0.03)
