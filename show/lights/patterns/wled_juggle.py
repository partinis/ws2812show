"""WLED-inspired effect adaptation: Juggle (WLED effect ID 64).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 64
WLED_EFFECT_NAME = 'Juggle'
WLED_FLAGS = '1'

class Juggle(Pattern):
    @classmethod
    def get_id(cls):
        return 371

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'balls', WLED_EFFECT_ID, WLED_FLAGS)
