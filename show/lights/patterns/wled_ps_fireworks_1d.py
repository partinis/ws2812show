"""WLED-inspired effect adaptation: PS Fireworks 1D (WLED effect ID 205).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 205
WLED_EFFECT_NAME = 'PS Fireworks 1D'
WLED_FLAGS = '1'

class PSFireworks1D(Pattern):
    @classmethod
    def get_id(cls):
        return 498

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fireworks', WLED_EFFECT_ID, WLED_FLAGS)
