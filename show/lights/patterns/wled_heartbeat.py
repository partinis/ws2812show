"""WLED-inspired effect adaptation: Heartbeat (WLED effect ID 100).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 100
WLED_EFFECT_NAME = 'Heartbeat'
WLED_FLAGS = '1'

class Heartbeat(Pattern):
    @classmethod
    def get_id(cls):
        return 368

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'pulse', WLED_EFFECT_ID, WLED_FLAGS)
