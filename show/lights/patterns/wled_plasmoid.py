"""WLED-inspired effect adaptation: Plasmoid (WLED effect ID 133).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 133
WLED_EFFECT_NAME = 'Plasmoid'
WLED_FLAGS = '1A'

class Plasmoid(Pattern):
    @classmethod
    def get_id(cls):
        return 407

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
