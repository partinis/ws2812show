"""WLED-inspired effect adaptation: PS 1D Balance (WLED effect ID 209).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 209
WLED_EFFECT_NAME = 'PS 1D Balance'
WLED_FLAGS = '1'

class PS1DBalance(Pattern):
    @classmethod
    def get_id(cls):
        return 502

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'particle', WLED_EFFECT_ID, WLED_FLAGS)
