"""WLED-inspired effect adaptation: Gradient (WLED effect ID 46).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 46
WLED_EFFECT_NAME = 'Gradient'
WLED_FLAGS = '1'

class Gradient(Pattern):
    @classmethod
    def get_id(cls):
        return 362

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
