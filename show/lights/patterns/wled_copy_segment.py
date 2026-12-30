"""WLED-inspired effect adaptation: Copy Segment (WLED effect ID 220).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 220
WLED_EFFECT_NAME = 'Copy Segment'
WLED_FLAGS = '1'

class CopySegment(Pattern):
    @classmethod
    def get_id(cls):
        return 514

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'copy', WLED_EFFECT_ID, WLED_FLAGS)
