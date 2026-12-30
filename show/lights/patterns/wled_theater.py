"""WLED-inspired effect adaptation: Theater (WLED effect ID 13).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 13
WLED_EFFECT_NAME = 'Theater'
WLED_FLAGS = '1'

class Theater(Pattern):
    @classmethod
    def get_id(cls):
        return 461

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
