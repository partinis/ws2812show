"""WLED-inspired effect adaptation: Dancing Shadows (WLED effect ID 112).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 112
WLED_EFFECT_NAME = 'Dancing Shadows'
WLED_FLAGS = '1'

class DancingShadows(Pattern):
    @classmethod
    def get_id(cls):
        return 331

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'shadow', WLED_EFFECT_ID, WLED_FLAGS)
