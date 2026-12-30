"""WLED-inspired effect adaptation: Dynamic Smooth (WLED effect ID 117).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 117
WLED_EFFECT_NAME = 'Dynamic Smooth'
WLED_FLAGS = '1'

class DynamicSmooth(Pattern):
    @classmethod
    def get_id(cls):
        return 339

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'random', WLED_EFFECT_ID, WLED_FLAGS)
