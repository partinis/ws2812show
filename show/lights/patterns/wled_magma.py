"""WLED-inspired effect adaptation: Magma (WLED effect ID 224).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 224
WLED_EFFECT_NAME = 'Magma'
WLED_FLAGS = '1'

class Magma(Pattern):
    @classmethod
    def get_id(cls):
        return 518

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'lava', WLED_EFFECT_ID, WLED_FLAGS)
