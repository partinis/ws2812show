"""WLED-inspired effect adaptation: PS Spray 1D (WLED effect ID 208).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 208
WLED_EFFECT_NAME = 'PS Spray 1D'
WLED_FLAGS = '1'

class PSSpray1D(Pattern):
    @classmethod
    def get_id(cls):
        return 501

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'particle', WLED_EFFECT_ID, WLED_FLAGS)
