"""WLED-inspired effect adaptation: Dissolve Rnd (WLED effect ID 19).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 19
WLED_EFFECT_NAME = 'Dissolve Rnd'
WLED_FLAGS = '1'

class DissolveRnd(Pattern):
    @classmethod
    def get_id(cls):
        return 333

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wipe', WLED_EFFECT_ID, WLED_FLAGS)
