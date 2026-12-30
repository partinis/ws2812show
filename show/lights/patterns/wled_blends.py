"""WLED-inspired effect adaptation: Blends (WLED effect ID 115).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 115
WLED_EFFECT_NAME = 'Blends'
WLED_FLAGS = '1'

class Blends(Pattern):
    @classmethod
    def get_id(cls):
        return 304

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'stream', WLED_EFFECT_ID, WLED_FLAGS)
