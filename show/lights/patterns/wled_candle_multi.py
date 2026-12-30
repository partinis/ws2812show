"""WLED-inspired effect adaptation: Candle Multi (WLED effect ID 102).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 102
WLED_EFFECT_NAME = 'Candle Multi'
WLED_FLAGS = '1'

class CandleMulti(Pattern):
    @classmethod
    def get_id(cls):
        return 313

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'candle', WLED_EFFECT_ID, WLED_FLAGS)
