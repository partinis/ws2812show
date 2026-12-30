"""WLED-inspired effect adaptation: Crazy Bees (WLED effect ID 119).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 119
WLED_EFFECT_NAME = 'Crazy Bees'
WLED_FLAGS = '2'

class CrazyBees(Pattern):
    @classmethod
    def get_id(cls):
        return 327

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
