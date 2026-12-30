"""WLED-inspired effect adaptation: Two Areas Legacy (WLED effect ID 235).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 235
WLED_EFFECT_NAME = 'Two Areas Legacy'
WLED_FLAGS = '1'

class TwoAreasLegacy(Pattern):
    @classmethod
    def get_id(cls):
        return 529

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'twoareas', WLED_EFFECT_ID, WLED_FLAGS)
