"""WLED-inspired effect adaptation: Waterfall (WLED effect ID 140).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 140
WLED_EFFECT_NAME = 'Waterfall'
WLED_FLAGS = '1A'

class Waterfall(Pattern):
    @classmethod
    def get_id(cls):
        return 472

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
