"""WLED-inspired effect adaptation: Julia (WLED effect ID 168).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 168
WLED_EFFECT_NAME = 'Julia'
WLED_FLAGS = '2'

class Julia(Pattern):
    @classmethod
    def get_id(cls):
        return 373

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'plasma', WLED_EFFECT_ID, WLED_FLAGS)
