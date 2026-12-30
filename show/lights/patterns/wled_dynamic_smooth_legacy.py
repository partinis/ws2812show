"""WLED-inspired effect adaptation: Dynamic Smooth Legacy (WLED effect ID 230).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 230
WLED_EFFECT_NAME = 'Dynamic Smooth Legacy'
WLED_FLAGS = '1'

class DynamicSmoothLegacy(Pattern):
    @classmethod
    def get_id(cls):
        return 524

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
