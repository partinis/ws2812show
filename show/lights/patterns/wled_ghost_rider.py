"""WLED-inspired effect adaptation: Ghost Rider (WLED effect ID 120).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 120
WLED_EFFECT_NAME = 'Ghost Rider'
WLED_FLAGS = '2'

class GhostRider(Pattern):
    @classmethod
    def get_id(cls):
        return 360

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
