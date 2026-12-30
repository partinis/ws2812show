"""WLED-inspired effect adaptation: Matrix (WLED effect ID 153).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 153
WLED_EFFECT_NAME = 'Matrix'
WLED_FLAGS = '2'

class Matrix(Pattern):
    @classmethod
    def get_id(cls):
        return 380

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'matrix', WLED_EFFECT_ID, WLED_FLAGS)
