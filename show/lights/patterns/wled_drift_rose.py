"""WLED-inspired effect adaptation: Drift Rose (WLED effect ID 123).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 123
WLED_EFFECT_NAME = 'Drift Rose'
WLED_FLAGS = '2'

class DriftRose(Pattern):
    @classmethod
    def get_id(cls):
        return 336

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'vortex', WLED_EFFECT_ID, WLED_FLAGS)
