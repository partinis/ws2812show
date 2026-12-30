"""WLED-inspired effect adaptation: Scanner Dual (WLED effect ID 60).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 60
WLED_EFFECT_NAME = 'Scanner Dual'
WLED_FLAGS = '1'

class ScannerDual(Pattern):
    @classmethod
    def get_id(cls):
        return 429

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
