"""WLED-inspired effect adaptation: Firenoise (WLED effect ID 149).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 149
WLED_EFFECT_NAME = 'Firenoise'
WLED_FLAGS = '2'

class Firenoise(Pattern):
    @classmethod
    def get_id(cls):
        return 346

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fire', WLED_EFFECT_ID, WLED_FLAGS)
