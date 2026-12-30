"""WLED-inspired effect adaptation: Ants (WLED effect ID 225).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 225
WLED_EFFECT_NAME = 'Ants'
WLED_FLAGS = '1'

class Ants(Pattern):
    @classmethod
    def get_id(cls):
        return 519

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'ants', WLED_EFFECT_ID, WLED_FLAGS)
