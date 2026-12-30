"""WLED-inspired effect adaptation: PS Volcano (WLED effect ID 187).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 187
WLED_EFFECT_NAME = 'PS Volcano'
WLED_FLAGS = '2'

class PSVolcano(Pattern):
    @classmethod
    def get_id(cls):
        return 479

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'volcano', WLED_EFFECT_ID, WLED_FLAGS)
