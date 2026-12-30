"""WLED-inspired effect adaptation: Colored Bursts (WLED effect ID 167).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 167
WLED_EFFECT_NAME = 'Colored Bursts'
WLED_FLAGS = '2'

class ColoredBursts(Pattern):
    @classmethod
    def get_id(cls):
        return 322

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
