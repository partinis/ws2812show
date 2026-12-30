"""WLED-inspired effect adaptation: Sweep Random (WLED effect ID 36).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 36
WLED_EFFECT_NAME = 'Sweep Random'
WLED_FLAGS = '1'

class SweepRandom(Pattern):
    @classmethod
    def get_id(cls):
        return 456

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wipe', WLED_EFFECT_ID, WLED_FLAGS)
