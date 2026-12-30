"""WLED-inspired effect adaptation: Aurora (WLED effect ID 38).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 38
WLED_EFFECT_NAME = 'Aurora'
WLED_FLAGS = '1'

class Aurora(Pattern):
    @classmethod
    def get_id(cls):
        return 302

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
