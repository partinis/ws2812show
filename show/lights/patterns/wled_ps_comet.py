"""WLED-inspired effect adaptation: PS Comet (WLED effect ID 227).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 227
WLED_EFFECT_NAME = 'PS Comet'
WLED_FLAGS = '1'

class PSComet(Pattern):
    @classmethod
    def get_id(cls):
        return 521

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'comet', WLED_EFFECT_ID, WLED_FLAGS)
