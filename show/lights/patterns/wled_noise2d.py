"""WLED-inspired effect adaptation: Noise2D (WLED effect ID 146).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 146
WLED_EFFECT_NAME = 'Noise2D'
WLED_FLAGS = '2'

class Noise2D(Pattern):
    @classmethod
    def get_id(cls):
        return 391

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
