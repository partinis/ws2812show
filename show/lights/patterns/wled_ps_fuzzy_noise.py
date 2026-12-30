"""WLED-inspired effect adaptation: PS Fuzzy Noise (WLED effect ID 191).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 191
WLED_EFFECT_NAME = 'PS Fuzzy Noise'
WLED_FLAGS = '2'

class PSFuzzyNoise(Pattern):
    @classmethod
    def get_id(cls):
        return 483

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
