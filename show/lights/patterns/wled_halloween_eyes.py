"""WLED-inspired effect adaptation: Halloween Eyes (WLED effect ID 82).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 82
WLED_EFFECT_NAME = 'Halloween Eyes'
WLED_FLAGS = '1'

class HalloweenEyes(Pattern):
    @classmethod
    def get_id(cls):
        return 367

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'shadow', WLED_EFFECT_ID, WLED_FLAGS)
