"""WLED-inspired effect adaptation: PS Starburst (WLED effect ID 211).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 211
WLED_EFFECT_NAME = 'PS Starburst'
WLED_FLAGS = '1'

class PSStarburst(Pattern):
    @classmethod
    def get_id(cls):
        return 504

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fireworks', WLED_EFFECT_ID, WLED_FLAGS)
