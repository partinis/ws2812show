"""WLED-inspired effect adaptation: Saw (WLED effect ID 16).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 16
WLED_EFFECT_NAME = 'Saw'
WLED_FLAGS = '1'

class Saw(Pattern):
    @classmethod
    def get_id(cls):
        return 425

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
