"""WLED-inspired effect adaptation: Lissajous (WLED effect ID 176).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 176
WLED_EFFECT_NAME = 'Lissajous'
WLED_FLAGS = '2A'

class Lissajous(Pattern):
    @classmethod
    def get_id(cls):
        return 377

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'plasma', WLED_EFFECT_ID, WLED_FLAGS)
