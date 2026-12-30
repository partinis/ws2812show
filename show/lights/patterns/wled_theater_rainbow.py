"""WLED-inspired effect adaptation: Theater Rainbow (WLED effect ID 14).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 14
WLED_EFFECT_NAME = 'Theater Rainbow'
WLED_FLAGS = '1'

class TheaterRainbow(Pattern):
    @classmethod
    def get_id(cls):
        return 462

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
