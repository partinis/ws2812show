"""WLED-inspired effect adaptation: Plasma (WLED effect ID 97).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 97
WLED_EFFECT_NAME = 'Plasma'
WLED_FLAGS = '1'

class Plasma(Pattern):
    @classmethod
    def get_id(cls):
        return 405

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'plasma', WLED_EFFECT_ID, WLED_FLAGS)
