"""WLED-inspired effect adaptation: Colorwaves (WLED effect ID 67).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 67
WLED_EFFECT_NAME = 'Colorwaves'
WLED_FLAGS = '1'

class Colorwaves(Pattern):
    @classmethod
    def get_id(cls):
        return 326

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'rainbow', WLED_EFFECT_ID, WLED_FLAGS)
