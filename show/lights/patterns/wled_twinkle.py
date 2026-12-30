"""WLED-inspired effect adaptation: Twinkle (WLED effect ID 17).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 17
WLED_EFFECT_NAME = 'Twinkle'
WLED_FLAGS = '1'

class Twinkle(Pattern):
    @classmethod
    def get_id(cls):
        return 466

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'sparkle', WLED_EFFECT_ID, WLED_FLAGS)
