"""WLED-inspired effect adaptation: Ripple Rainbow (WLED effect ID 99).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 99
WLED_EFFECT_NAME = 'Ripple Rainbow'
WLED_FLAGS = '12'

class RippleRainbow(Pattern):
    @classmethod
    def get_id(cls):
        return 421

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
