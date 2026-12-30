"""WLED-inspired effect adaptation: Solid (WLED effect ID 0).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 0
WLED_EFFECT_NAME = 'Solid'
WLED_FLAGS = '1'

class Solid(Pattern):
    @classmethod
    def get_id(cls):
        return 437

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
