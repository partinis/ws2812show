"""WLED-inspired effect adaptation: Stream (WLED effect ID 39).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 39
WLED_EFFECT_NAME = 'Stream'
WLED_FLAGS = '1'

class Stream(Pattern):
    @classmethod
    def get_id(cls):
        return 448

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'stream', WLED_EFFECT_ID, WLED_FLAGS)
