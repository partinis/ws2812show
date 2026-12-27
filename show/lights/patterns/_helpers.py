"""Shared compatibility and color helpers for the extra LED patterns.

These helpers use the RGB-tuple indexing style visible in the supplied patterns
(strip[index] = (r, g, b)) and fall back to rpi_ws281x-style setPixelColor.
"""
import colorsys
import math
import random
import time

BLACK = (0, 0, 0)


def clamp(value, low=0, high=255):
    return max(low, min(high, int(value)))


def rgb(r, g, b):
    return (clamp(r), clamp(g), clamp(b))


def hsv(h, s=1.0, v=1.0):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, max(0.0, min(1.0, s)), max(0.0, min(1.0, v)))
    return rgb(r * 255, g * 255, b * 255)


def wheel(position):
    """Return a full-brightness RGB color for a 0..255 color-wheel position."""
    return hsv((int(position) % 256) / 256.0)


def scale(color, amount):
    amount = max(0.0, min(1.0, float(amount)))
    return rgb(color[0] * amount, color[1] * amount, color[2] * amount)


def blend(a, b, amount):
    amount = max(0.0, min(1.0, float(amount)))
    return rgb(a[0] + (b[0] - a[0]) * amount,
               a[1] + (b[1] - a[1]) * amount,
               a[2] + (b[2] - a[2]) * amount)


def add(a, b):
    return rgb(a[0] + b[0], a[1] + b[1], a[2] + b[2])


def state_color(state, name, default):
    try:
        value = getattr(state, name)
        if isinstance(value, (tuple, list)) and len(value) >= 3:
            return rgb(value[0], value[1], value[2])
    except Exception:
        pass
    return default


def set_pixel(strip, index, color):
    """Set one pixel, preferring the tuple indexing used in the supplied code."""
    n = len(strip)
    if n <= 0:
        return
    index %= n
    color = rgb(*color)
    try:
        strip[index] = color
        return
    except Exception:
        pass
    setter = getattr(strip, 'setPixelColor', None)
    if callable(setter):
        packed = (color[0] << 16) | (color[1] << 8) | color[2]
        setter(index, packed)


def fill(strip, color):
    color = rgb(*color)
    method = getattr(strip, 'fill', None)
    if callable(method):
        try:
            method(color)
            return
        except Exception:
            pass
    for i in range(len(strip)):
        set_pixel(strip, i, color)


def show(strip):
    method = getattr(strip, 'show', None)
    if callable(method):
        method()


def frame(strip, delay=0.025):
    show(strip)
    if delay and delay > 0:
        time.sleep(delay)


def get_strip_length(strip):
    return max(0, len(strip))
