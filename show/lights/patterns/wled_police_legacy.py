"""WLED-inspired effect adaptation: Police Legacy (WLED effect ID 233).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 233
WLED_EFFECT_NAME = 'Police Legacy'
WLED_FLAGS = '1'

class PoliceLegacy(Pattern):
    @classmethod
    def get_id(cls):
        return 527

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'strobe', WLED_EFFECT_ID, WLED_FLAGS)
