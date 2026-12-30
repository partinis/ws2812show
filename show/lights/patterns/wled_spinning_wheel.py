"""WLED-inspired effect adaptation: Spinning Wheel (WLED effect ID 222).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 222
WLED_EFFECT_NAME = 'Spinning Wheel'
WLED_FLAGS = '1'

class SpinningWheel(Pattern):
    @classmethod
    def get_id(cls):
        return 516

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wheel', WLED_EFFECT_ID, WLED_FLAGS)
