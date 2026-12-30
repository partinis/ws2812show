"""WLED-inspired effect adaptation: Tetrix (WLED effect ID 44).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 44
WLED_EFFECT_NAME = 'Tetrix'
WLED_FLAGS = '1'

class Tetrix(Pattern):
    @classmethod
    def get_id(cls):
        return 460

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'tetrix', WLED_EFFECT_ID, WLED_FLAGS)
