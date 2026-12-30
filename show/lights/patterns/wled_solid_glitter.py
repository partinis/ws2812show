"""WLED-inspired effect adaptation: Solid Glitter (WLED effect ID 103).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 103
WLED_EFFECT_NAME = 'Solid Glitter'
WLED_FLAGS = '1'

class SolidGlitter(Pattern):
    @classmethod
    def get_id(cls):
        return 438

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'sparkle', WLED_EFFECT_ID, WLED_FLAGS)
