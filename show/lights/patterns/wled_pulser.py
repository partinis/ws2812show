"""WLED-inspired effect adaptation: Pulser (WLED effect ID 162).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 162
WLED_EFFECT_NAME = 'Pulser'
WLED_FLAGS = '2'

class Pulser(Pattern):
    @classmethod
    def get_id(cls):
        return 413

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
