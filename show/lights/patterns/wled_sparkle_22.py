"""WLED-inspired effect adaptation: Sparkle+ (WLED effect ID 22).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 22
WLED_EFFECT_NAME = 'Sparkle+'
WLED_FLAGS = '1'

class Sparkle(Pattern):
    @classmethod
    def get_id(cls):
        return 444

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'sparkle', WLED_EFFECT_ID, WLED_FLAGS)
