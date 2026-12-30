"""WLED-inspired effect adaptation: Pacifica (WLED effect ID 101).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 101
WLED_EFFECT_NAME = 'Pacifica'
WLED_FLAGS = '1'

class Pacifica(Pattern):
    @classmethod
    def get_id(cls):
        return 397

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
