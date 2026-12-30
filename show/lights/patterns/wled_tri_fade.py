"""WLED-inspired effect adaptation: Tri Fade (WLED effect ID 56).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 56
WLED_EFFECT_NAME = 'Tri Fade'
WLED_FLAGS = '1'

class TriFade(Pattern):
    @classmethod
    def get_id(cls):
        return 464

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'pulse', WLED_EFFECT_ID, WLED_FLAGS)
