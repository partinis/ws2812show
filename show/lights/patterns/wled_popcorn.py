"""WLED-inspired effect adaptation: Popcorn (WLED effect ID 95).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 95
WLED_EFFECT_NAME = 'Popcorn'
WLED_FLAGS = '1'

class Popcorn(Pattern):
    @classmethod
    def get_id(cls):
        return 409

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'balls', WLED_EFFECT_ID, WLED_FLAGS)
