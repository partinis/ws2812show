"""WLED-inspired effect adaptation: Candy Cane Legacy (WLED effect ID 228).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 228
WLED_EFFECT_NAME = 'Candy Cane Legacy'
WLED_FLAGS = '1'

class CandyCaneLegacy(Pattern):
    @classmethod
    def get_id(cls):
        return 522

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
