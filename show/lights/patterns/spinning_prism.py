"""A rotating glass prism effect refracts a moving beam into spectral bands."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SpinningPrism(Pattern):
    @classmethod
    def get_id(cls):
        return 164

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(105):
            angle=tick*0.085
            for i in range(n):
                x=i/max(1,n-1)
                refract=(x*2-1)*math.cos(angle)+0.35*math.sin(angle+x*4)
                hue=(0.5+refract*0.34+tick*0.001)%1
                flash=max(0.0,1-abs(math.sin(refract*8+angle*2))/0.12)
                set_pixel(strip,i,add(hsv(hue,0.9,0.45+0.45*(0.5+0.5*math.sin(refract*5-angle))), (int(180*flash),int(180*flash),int(210*flash))))
            frame(strip,0.025)
