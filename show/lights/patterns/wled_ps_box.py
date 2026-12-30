"""WLED-inspired effect adaptation: PS Box (WLED effect ID 193).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 193
WLED_EFFECT_NAME = 'PS Box'
WLED_FLAGS = '2'

class PSBox(Pattern):
    @classmethod
    def get_id(cls):
        return 485

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'particle', WLED_EFFECT_ID, WLED_FLAGS)
