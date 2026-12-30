"""WLED-inspired effect adaptation: Lighthouse (WLED effect ID 41).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 41
WLED_EFFECT_NAME = 'Lighthouse'
WLED_FLAGS = '1'

class Lighthouse(Pattern):
    @classmethod
    def get_id(cls):
        return 375

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
