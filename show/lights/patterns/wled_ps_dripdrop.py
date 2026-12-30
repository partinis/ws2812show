"""WLED-inspired effect adaptation: PS DripDrop (WLED effect ID 202).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 202
WLED_EFFECT_NAME = 'PS DripDrop'
WLED_FLAGS = '1'

class PSDripDrop(Pattern):
    @classmethod
    def get_id(cls):
        return 495

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
