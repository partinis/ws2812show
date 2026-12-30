"""WLED-inspired effect adaptation: Pride 2015 (WLED effect ID 63).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 63
WLED_EFFECT_NAME = 'Pride 2015'
WLED_FLAGS = '1'

class Pride2015(Pattern):
    @classmethod
    def get_id(cls):
        return 410

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'rainbow', WLED_EFFECT_ID, WLED_FLAGS)
