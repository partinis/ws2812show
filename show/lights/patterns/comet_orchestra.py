"""Several comet heads move in choreographed timing with separate color signatures."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CometOrchestra(Pattern):
    @classmethod
    def get_id(cls):
        return 200

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            pixels=[(0,0,1)]*n
            for j in range(5):
                head=(tick*(0.8+j*0.23)+j*n/5)%(n+8)-4
                hue=j/5
                for k in range(max(3,n//12)):
                    p=int(head-k)
                    if 0<=p<n: pixels[p]=add(pixels[p],hsv(hue,0.84,max(0,1-k/max(3,n//12))**1.5))
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.025)
