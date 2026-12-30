"""WLED-inspired effect adaptation: PS Sparkler (WLED effect ID 206).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 206
WLED_EFFECT_NAME = 'PS Sparkler'
WLED_FLAGS = '1'

class PSSparkler(Pattern):
    @classmethod
    def get_id(cls):
        return 499

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'sparkle', WLED_EFFECT_ID, WLED_FLAGS)
