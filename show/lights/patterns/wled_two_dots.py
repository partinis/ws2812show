"""WLED-inspired effect adaptation: Two Dots (WLED effect ID 50).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 50
WLED_EFFECT_NAME = 'Two Dots'
WLED_FLAGS = '1'

class TwoDots(Pattern):
    @classmethod
    def get_id(cls):
        return 470

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
