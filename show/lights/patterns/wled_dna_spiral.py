"""WLED-inspired effect adaptation: DNA Spiral (WLED effect ID 182).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 182
WLED_EFFECT_NAME = 'DNA Spiral'
WLED_FLAGS = '2'

class DNASpiral(Pattern):
    @classmethod
    def get_id(cls):
        return 330

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'matrix', WLED_EFFECT_ID, WLED_FLAGS)
