"""WLED-inspired effect adaptation: PS Hourglass (WLED effect ID 207).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 207
WLED_EFFECT_NAME = 'PS Hourglass'
WLED_FLAGS = '1'

class PSHourglass(Pattern):
    @classmethod
    def get_id(cls):
        return 500

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'hourglass', WLED_EFFECT_ID, WLED_FLAGS)
