"""WLED-inspired effect adaptation: Candle (WLED effect ID 88).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 88
WLED_EFFECT_NAME = 'Candle'
WLED_FLAGS = '1'

class Candle(Pattern):
    @classmethod
    def get_id(cls):
        return 312

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'candle', WLED_EFFECT_ID, WLED_FLAGS)
