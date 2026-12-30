"""WLED-inspired effect adaptation: Matripix (WLED effect ID 131).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 131
WLED_EFFECT_NAME = 'Matripix'
WLED_FLAGS = '1A'

class Matripix(Pattern):
    @classmethod
    def get_id(cls):
        return 379

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'matrix', WLED_EFFECT_ID, WLED_FLAGS)
