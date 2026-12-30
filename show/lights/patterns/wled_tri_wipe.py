"""WLED-inspired effect adaptation: Tri Wipe (WLED effect ID 55).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 55
WLED_EFFECT_NAME = 'Tri Wipe'
WLED_FLAGS = '1'

class TriWipe(Pattern):
    @classmethod
    def get_id(cls):
        return 465

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wipe', WLED_EFFECT_ID, WLED_FLAGS)
