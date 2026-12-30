"""WLED-inspired effect adaptation: Soap (WLED effect ID 125).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 125
WLED_EFFECT_NAME = 'Soap'
WLED_FLAGS = '2'

class Soap(Pattern):
    @classmethod
    def get_id(cls):
        return 436

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
