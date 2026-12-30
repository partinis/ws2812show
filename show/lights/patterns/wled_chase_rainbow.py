"""WLED-inspired effect adaptation: Chase Rainbow (WLED effect ID 30).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 30
WLED_EFFECT_NAME = 'Chase Rainbow'
WLED_FLAGS = '1'

class ChaseRainbow(Pattern):
    @classmethod
    def get_id(cls):
        return 319

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
