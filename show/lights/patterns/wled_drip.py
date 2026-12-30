"""WLED-inspired effect adaptation: Drip (WLED effect ID 96).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 96
WLED_EFFECT_NAME = 'Drip'
WLED_FLAGS = '1'

class Drip(Pattern):
    @classmethod
    def get_id(cls):
        return 337

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
