"""WLED-inspired effect adaptation: Image (WLED effect ID 53).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 53
WLED_EFFECT_NAME = 'Image'
WLED_FLAGS = '1'

class Image(Pattern):
    @classmethod
    def get_id(cls):
        return 478

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'image', WLED_EFFECT_ID, WLED_FLAGS)
