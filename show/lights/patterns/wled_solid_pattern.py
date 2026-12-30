"""WLED-inspired effect adaptation: Solid Pattern (WLED effect ID 83).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 83
WLED_EFFECT_NAME = 'Solid Pattern'
WLED_FLAGS = '1'

class SolidPattern(Pattern):
    @classmethod
    def get_id(cls):
        return 439

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'spots', WLED_EFFECT_ID, WLED_FLAGS)
