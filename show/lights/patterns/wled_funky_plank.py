"""WLED-inspired effect adaptation: Funky Plank (WLED effect ID 160).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 160
WLED_EFFECT_NAME = 'Funky Plank'
WLED_FLAGS = '2A'

class FunkyPlank(Pattern):
    @classmethod
    def get_id(cls):
        return 357

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
