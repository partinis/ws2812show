"""WLED-inspired effect adaptation: Solid Pattern Tri (WLED effect ID 84).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 84
WLED_EFFECT_NAME = 'Solid Pattern Tri'
WLED_FLAGS = '1'

class SolidPatternTri(Pattern):
    @classmethod
    def get_id(cls):
        return 440

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'spots', WLED_EFFECT_ID, WLED_FLAGS)
