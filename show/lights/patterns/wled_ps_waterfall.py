"""WLED-inspired effect adaptation: PS Waterfall (WLED effect ID 196).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 196
WLED_EFFECT_NAME = 'PS Waterfall'
WLED_FLAGS = '2'

class PSWaterfall(Pattern):
    @classmethod
    def get_id(cls):
        return 488

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
