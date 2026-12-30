"""WLED-inspired effect adaptation: Colorloop (WLED effect ID 8).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 8
WLED_EFFECT_NAME = 'Colorloop'
WLED_FLAGS = '1'

class Colorloop(Pattern):
    @classmethod
    def get_id(cls):
        return 324

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'rainbow', WLED_EFFECT_ID, WLED_FLAGS)
