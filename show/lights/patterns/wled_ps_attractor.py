"""WLED-inspired effect adaptation: PS Attractor (WLED effect ID 194).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 194
WLED_EFFECT_NAME = 'PS Attractor'
WLED_FLAGS = '2A'

class PSAttractor(Pattern):
    @classmethod
    def get_id(cls):
        return 486

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'attractor', WLED_EFFECT_ID, WLED_FLAGS)
