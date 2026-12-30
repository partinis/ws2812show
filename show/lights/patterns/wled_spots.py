"""WLED-inspired effect adaptation: Spots (WLED effect ID 85).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 85
WLED_EFFECT_NAME = 'Spots'
WLED_FLAGS = '1'

class Spots(Pattern):
    @classmethod
    def get_id(cls):
        return 445

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'spots', WLED_EFFECT_ID, WLED_FLAGS)
