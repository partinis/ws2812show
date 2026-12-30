"""WLED-inspired effect adaptation: Phased Noise (WLED effect ID 109).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 109
WLED_EFFECT_NAME = 'Phased Noise'
WLED_FLAGS = '1'

class PhasedNoise(Pattern):
    @classmethod
    def get_id(cls):
        return 402

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
