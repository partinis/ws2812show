"""WLED-inspired effect adaptation: Scrolling Text (WLED effect ID 122).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 122
WLED_EFFECT_NAME = 'Scrolling Text'
WLED_FLAGS = '2'

class ScrollingText(Pattern):
    @classmethod
    def get_id(cls):
        return 430

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
