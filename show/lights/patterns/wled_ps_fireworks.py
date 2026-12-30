"""WLED-inspired effect adaptation: PS Fireworks (WLED effect ID 189).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 189
WLED_EFFECT_NAME = 'PS Fireworks'
WLED_FLAGS = '2'

class PSFireworks(Pattern):
    @classmethod
    def get_id(cls):
        return 481

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fireworks', WLED_EFFECT_ID, WLED_FLAGS)
