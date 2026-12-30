"""WLED-inspired effect adaptation: Rainbow Runner (WLED effect ID 33).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 33
WLED_EFFECT_NAME = 'Rainbow Runner'
WLED_FLAGS = '1'

class RainbowRunner(Pattern):
    @classmethod
    def get_id(cls):
        return 417

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'rainbow', WLED_EFFECT_ID, WLED_FLAGS)
