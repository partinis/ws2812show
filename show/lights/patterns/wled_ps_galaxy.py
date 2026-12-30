"""WLED-inspired effect adaptation: PS Galaxy (WLED effect ID 217).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 217
WLED_EFFECT_NAME = 'PS Galaxy'
WLED_FLAGS = '2'

class PSGalaxy(Pattern):
    @classmethod
    def get_id(cls):
        return 494

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'stars', WLED_EFFECT_ID, WLED_FLAGS)
