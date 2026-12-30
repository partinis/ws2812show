"""WLED-inspired effect adaptation: PS Fire (WLED effect ID 188).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 188
WLED_EFFECT_NAME = 'PS Fire'
WLED_FLAGS = '2'

class PSFire(Pattern):
    @classmethod
    def get_id(cls):
        return 480

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fire', WLED_EFFECT_ID, WLED_FLAGS)
