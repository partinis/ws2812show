"""WLED-inspired effect adaptation: Flow (WLED effect ID 110).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 110
WLED_EFFECT_NAME = 'Flow'
WLED_FLAGS = '1'

class Flow(Pattern):
    @classmethod
    def get_id(cls):
        return 350

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'stream', WLED_EFFECT_ID, WLED_FLAGS)
