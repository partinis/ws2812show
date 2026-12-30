"""WLED-inspired effect adaptation: Blurz (WLED effect ID 163).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 163
WLED_EFFECT_NAME = 'Blurz'
WLED_FLAGS = '1A'

class Blurz(Pattern):
    @classmethod
    def get_id(cls):
        return 308

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
