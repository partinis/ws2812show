"""WLED-inspired effect adaptation: Noise Pal (WLED effect ID 107).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 107
WLED_EFFECT_NAME = 'Noise Pal'
WLED_FLAGS = '1'

class NoisePal(Pattern):
    @classmethod
    def get_id(cls):
        return 390

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
