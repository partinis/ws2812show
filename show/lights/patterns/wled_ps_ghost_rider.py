"""WLED-inspired effect adaptation: PS Ghost Rider (WLED effect ID 200).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 200
WLED_EFFECT_NAME = 'PS Ghost Rider'
WLED_FLAGS = '2'

class PSGhostRider(Pattern):
    @classmethod
    def get_id(cls):
        return 492

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'comet', WLED_EFFECT_ID, WLED_FLAGS)
