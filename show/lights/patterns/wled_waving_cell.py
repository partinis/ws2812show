"""WLED-inspired effect adaptation: Waving Cell (WLED effect ID 127).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 127
WLED_EFFECT_NAME = 'Waving Cell'
WLED_FLAGS = '2'

class WavingCell(Pattern):
    @classmethod
    def get_id(cls):
        return 475

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
