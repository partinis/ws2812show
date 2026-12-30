"""WLED-inspired effect adaptation: Drift (WLED effect ID 164).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 164
WLED_EFFECT_NAME = 'Drift'
WLED_FLAGS = '2'

class Drift(Pattern):
    @classmethod
    def get_id(cls):
        return 335

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'vortex', WLED_EFFECT_ID, WLED_FLAGS)
