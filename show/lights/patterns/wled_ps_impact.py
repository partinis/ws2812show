"""WLED-inspired effect adaptation: PS Impact (WLED effect ID 195).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 195
WLED_EFFECT_NAME = 'PS Impact'
WLED_FLAGS = '2'

class PSImpact(Pattern):
    @classmethod
    def get_id(cls):
        return 487

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fireworks', WLED_EFFECT_ID, WLED_FLAGS)
