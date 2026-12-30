"""WLED-inspired effect adaptation: Bouncing Balls (WLED effect ID 91).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 91
WLED_EFFECT_NAME = 'Bouncing Balls'
WLED_FLAGS = '1'

class BouncingBalls(Pattern):
    @classmethod
    def get_id(cls):
        return 309

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'balls', WLED_EFFECT_ID, WLED_FLAGS)
