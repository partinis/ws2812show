"""WLED-inspired effect adaptation: Metaballs (WLED effect ID 154).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 154
WLED_EFFECT_NAME = 'Metaballs'
WLED_FLAGS = '2'

class Metaballs(Pattern):
    @classmethod
    def get_id(cls):
        return 381

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'plasma', WLED_EFFECT_ID, WLED_FLAGS)
