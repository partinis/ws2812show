"""WLED-inspired effect adaptation: Dynamic (WLED effect ID 7).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 7
WLED_EFFECT_NAME = 'Dynamic'
WLED_FLAGS = '1'

class Dynamic(Pattern):
    @classmethod
    def get_id(cls):
        return 338

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'random', WLED_EFFECT_ID, WLED_FLAGS)
