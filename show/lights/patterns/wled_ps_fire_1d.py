"""WLED-inspired effect adaptation: PS Fire 1D (WLED effect ID 213).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 213
WLED_EFFECT_NAME = 'PS Fire 1D'
WLED_FLAGS = '1'

class PSFire1D(Pattern):
    @classmethod
    def get_id(cls):
        return 506

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fire', WLED_EFFECT_ID, WLED_FLAGS)
