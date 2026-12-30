"""WLED-inspired effect adaptation: Akemi (WLED effect ID 186).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 186
WLED_EFFECT_NAME = 'Akemi'
WLED_FLAGS = '2A'

class Akemi(Pattern):
    @classmethod
    def get_id(cls):
        return 300

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'dance', WLED_EFFECT_ID, WLED_FLAGS)
