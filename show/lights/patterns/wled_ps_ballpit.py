"""WLED-inspired effect adaptation: PS Ballpit (WLED effect ID 192).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 192
WLED_EFFECT_NAME = 'PS Ballpit'
WLED_FLAGS = '2'

class PSBallpit(Pattern):
    @classmethod
    def get_id(cls):
        return 484

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'balls', WLED_EFFECT_ID, WLED_FLAGS)
