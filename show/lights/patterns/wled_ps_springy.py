"""WLED-inspired effect adaptation: PS Springy (WLED effect ID 216).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 216
WLED_EFFECT_NAME = 'PS Springy'
WLED_FLAGS = '1'

class PSSpringy(Pattern):
    @classmethod
    def get_id(cls):
        return 509

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'spring', WLED_EFFECT_ID, WLED_FLAGS)
