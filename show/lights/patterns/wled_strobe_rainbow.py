"""WLED-inspired effect adaptation: Strobe Rainbow (WLED effect ID 24).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 24
WLED_EFFECT_NAME = 'Strobe Rainbow'
WLED_FLAGS = '1'

class StrobeRainbow(Pattern):
    @classmethod
    def get_id(cls):
        return 452

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'pulse', WLED_EFFECT_ID, WLED_FLAGS)
