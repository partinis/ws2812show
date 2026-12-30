"""WLED-inspired effect adaptation: PS Sonic Boom (WLED effect ID 215).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 215
WLED_EFFECT_NAME = 'PS Sonic Boom'
WLED_FLAGS = '1A'

class PSSonicBoom(Pattern):
    @classmethod
    def get_id(cls):
        return 508

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fireworks', WLED_EFFECT_ID, WLED_FLAGS)
