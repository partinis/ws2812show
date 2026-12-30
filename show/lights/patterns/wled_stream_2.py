"""WLED-inspired effect adaptation: Stream 2 (WLED effect ID 61).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 61
WLED_EFFECT_NAME = 'Stream 2'
WLED_FLAGS = '1'

class Stream2(Pattern):
    @classmethod
    def get_id(cls):
        return 449

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'stream', WLED_EFFECT_ID, WLED_FLAGS)
