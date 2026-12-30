"""WLED-inspired effect adaptation: Washing Machine (WLED effect ID 113).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 113
WLED_EFFECT_NAME = 'Washing Machine'
WLED_FLAGS = '1'

class WashingMachine(Pattern):
    @classmethod
    def get_id(cls):
        return 471

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'vortex', WLED_EFFECT_ID, WLED_FLAGS)
