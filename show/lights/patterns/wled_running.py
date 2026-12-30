"""WLED-inspired effect adaptation: Running (WLED effect ID 15).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 15
WLED_EFFECT_NAME = 'Running'
WLED_FLAGS = '1'

class Running(Pattern):
    @classmethod
    def get_id(cls):
        return 423

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
