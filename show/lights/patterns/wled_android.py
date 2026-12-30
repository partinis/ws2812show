"""WLED-inspired effect adaptation: Android (WLED effect ID 27).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 27
WLED_EFFECT_NAME = 'Android'
WLED_FLAGS = '1'

class Android(Pattern):
    @classmethod
    def get_id(cls):
        return 301

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
