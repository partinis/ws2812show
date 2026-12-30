"""WLED-inspired effect adaptation: PS Spray (WLED effect ID 197).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 197
WLED_EFFECT_NAME = 'PS Spray'
WLED_FLAGS = '2A'

class PSSpray(Pattern):
    @classmethod
    def get_id(cls):
        return 489

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'particle', WLED_EFFECT_ID, WLED_FLAGS)
