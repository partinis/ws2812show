"""WLED-inspired effect adaptation: Noisefire (WLED effect ID 143).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 143
WLED_EFFECT_NAME = 'Noisefire'
WLED_FLAGS = '1A'

class Noisefire(Pattern):
    @classmethod
    def get_id(cls):
        return 392

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fire', WLED_EFFECT_ID, WLED_FLAGS)
