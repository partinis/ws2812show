"""WLED-inspired effect adaptation: Puddlepeak (WLED effect ID 144).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 144
WLED_EFFECT_NAME = 'Puddlepeak'
WLED_FLAGS = '1A'

class Puddlepeak(Pattern):
    @classmethod
    def get_id(cls):
        return 411

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
