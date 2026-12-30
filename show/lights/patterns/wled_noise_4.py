"""WLED-inspired effect adaptation: Noise 4 (WLED effect ID 73).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 73
WLED_EFFECT_NAME = 'Noise 4'
WLED_FLAGS = '1'

class Noise4(Pattern):
    @classmethod
    def get_id(cls):
        return 389

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
