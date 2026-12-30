"""WLED-inspired effect adaptation: Slow Transition (WLED effect ID 219).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 219
WLED_EFFECT_NAME = 'Slow Transition'
WLED_FLAGS = '1'

class SlowTransition(Pattern):
    @classmethod
    def get_id(cls):
        return 512

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'transition', WLED_EFFECT_ID, WLED_FLAGS)
