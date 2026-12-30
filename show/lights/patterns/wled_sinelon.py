"""WLED-inspired effect adaptation: Sinelon (WLED effect ID 92).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 92
WLED_EFFECT_NAME = 'Sinelon'
WLED_FLAGS = '1'

class Sinelon(Pattern):
    @classmethod
    def get_id(cls):
        return 433

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
