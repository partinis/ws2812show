"""WLED-inspired effect adaptation: Chase Random (WLED effect ID 29).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 29
WLED_EFFECT_NAME = 'Chase Random'
WLED_FLAGS = '1'

class ChaseRandom(Pattern):
    @classmethod
    def get_id(cls):
        return 320

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
