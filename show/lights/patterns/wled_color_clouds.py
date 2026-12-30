"""WLED-inspired effect adaptation: Color Clouds (WLED effect ID 218).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 218
WLED_EFFECT_NAME = 'Color Clouds'
WLED_FLAGS = '1'

class ColorClouds(Pattern):
    @classmethod
    def get_id(cls):
        return 511

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'clouds', WLED_EFFECT_ID, WLED_FLAGS)
