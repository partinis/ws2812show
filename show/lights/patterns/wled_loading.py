"""WLED-inspired effect adaptation: Loading (WLED effect ID 47).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 47
WLED_EFFECT_NAME = 'Loading'
WLED_FLAGS = '1'

class Loading(Pattern):
    @classmethod
    def get_id(cls):
        return 378

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
