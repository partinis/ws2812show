"""WLED-inspired effect adaptation: Tartan (WLED effect ID 173).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 173
WLED_EFFECT_NAME = 'Tartan'
WLED_FLAGS = '2'

class Tartan(Pattern):
    @classmethod
    def get_id(cls):
        return 459

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'tartan', WLED_EFFECT_ID, WLED_FLAGS)
