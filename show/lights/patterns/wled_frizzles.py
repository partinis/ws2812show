"""WLED-inspired effect adaptation: Frizzles (WLED effect ID 177).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 177
WLED_EFFECT_NAME = 'Frizzles'
WLED_FLAGS = '2'

class Frizzles(Pattern):
    @classmethod
    def get_id(cls):
        return 356

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
