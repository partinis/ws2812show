"""WLED-inspired effect adaptation: Halloween Legacy (WLED effect ID 231).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 231
WLED_EFFECT_NAME = 'Halloween Legacy'
WLED_FLAGS = '1'

class HalloweenLegacy(Pattern):
    @classmethod
    def get_id(cls):
        return 525

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'eyes', WLED_EFFECT_ID, WLED_FLAGS)
