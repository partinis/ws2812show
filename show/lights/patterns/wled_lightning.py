"""WLED-inspired effect adaptation: Lightning (WLED effect ID 57).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 57
WLED_EFFECT_NAME = 'Lightning'
WLED_FLAGS = '1'

class Lightning(Pattern):
    @classmethod
    def get_id(cls):
        return 376

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'lightning', WLED_EFFECT_ID, WLED_FLAGS)
