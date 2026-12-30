"""WLED-inspired effect adaptation: Scan Dual (WLED effect ID 11).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 11
WLED_EFFECT_NAME = 'Scan Dual'
WLED_FLAGS = '1'

class ScanDual(Pattern):
    @classmethod
    def get_id(cls):
        return 427

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
