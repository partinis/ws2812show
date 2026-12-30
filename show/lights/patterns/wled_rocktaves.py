"""WLED-inspired effect adaptation: Rocktaves (WLED effect ID 185).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 185
WLED_EFFECT_NAME = 'Rocktaves'
WLED_FLAGS = '1A'

class Rocktaves(Pattern):
    @classmethod
    def get_id(cls):
        return 422

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'audio', WLED_EFFECT_ID, WLED_FLAGS)
