"""WLED-inspired effect adaptation: Blobs (WLED effect ID 121).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 121
WLED_EFFECT_NAME = 'Blobs'
WLED_FLAGS = '2'

class Blobs(Pattern):
    @classmethod
    def get_id(cls):
        return 307

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
