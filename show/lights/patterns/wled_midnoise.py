"""WLED-inspired effect adaptation: Midnoise (WLED effect ID 135).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 135
WLED_EFFECT_NAME = 'Midnoise'
WLED_FLAGS = '1A'

class Midnoise(Pattern):
    @classmethod
    def get_id(cls):
        return 384

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
