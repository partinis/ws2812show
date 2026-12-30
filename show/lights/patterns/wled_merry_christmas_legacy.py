"""WLED-inspired effect adaptation: Merry Christmas Legacy (WLED effect ID 232).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 232
WLED_EFFECT_NAME = 'Merry Christmas Legacy'
WLED_FLAGS = '1'

class MerryChristmasLegacy(Pattern):
    @classmethod
    def get_id(cls):
        return 526

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
