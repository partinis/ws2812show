"""WLED-inspired effect adaptation: Sindots (WLED effect ID 181).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 181
WLED_EFFECT_NAME = 'Sindots'
WLED_FLAGS = '2'

class Sindots(Pattern):
    @classmethod
    def get_id(cls):
        return 431

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
