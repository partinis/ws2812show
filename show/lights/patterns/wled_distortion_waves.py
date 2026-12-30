"""WLED-inspired effect adaptation: Distortion Waves (WLED effect ID 124).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 124
WLED_EFFECT_NAME = 'Distortion Waves'
WLED_FLAGS = '2'

class DistortionWaves(Pattern):
    @classmethod
    def get_id(cls):
        return 334

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wave', WLED_EFFECT_ID, WLED_FLAGS)
