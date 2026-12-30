"""WLED-inspired effect adaptation: Wipe Random (WLED effect ID 4).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 4
WLED_EFFECT_NAME = 'Wipe Random'
WLED_FLAGS = '1'

class WipeRandom(Pattern):
    @classmethod
    def get_id(cls):
        return 477

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wipe', WLED_EFFECT_ID, WLED_FLAGS)
